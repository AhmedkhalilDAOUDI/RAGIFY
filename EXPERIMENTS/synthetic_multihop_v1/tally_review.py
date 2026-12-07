"""Validate the local synthetic review and emit aggregate-only results."""
from collections import Counter
import json
from pathlib import Path
from statistics import mean, median

import compare
from ingestion import ingest
from preprocessing.strategies import chunk_document

HERE = Path(__file__).resolve().parent
REVIEW = HERE / 'review_v1'


def load(path):
    return json.loads(path.read_text())


def main():
    data, _ = compare.validate_lock()
    run = HERE / 'results'
    run_aggregate = load(run/'aggregate.json')
    review_meta = load(REVIEW/'metadata.json')
    judgments = load(REVIEW/'codex_judgments.private.json')
    key = load(REVIEW/'key.private.json')
    if run_aggregate['lock_sha256'] != compare.sha(compare.LOCK) or \
       review_meta['aggregate_sha256'] != compare.sha(run/'aggregate.json') or \
       judgments['blind_rows_sha256'] != compare.sha(REVIEW/'rows.private.json'):
        raise ValueError('Saved comparison or review fingerprint differs')
    labels = {key[row['blind_id']]['case_id']+'|'+key[row['blind_id']]['arm']: row
              for row in judgments['labels']}
    if len(labels) != 24 or len(key) != 24 or review_meta['citation_bindings_verified'] != 24:
        raise ValueError('Review is not exhaustive')
    cases = {case['id']: case for case in data['cases']}
    records = {(case, arm): load(run/f'{case}.{arm}.json')
               for case in cases for arm in compare.ARMS}
    chunk_docs = {chunk_document(ingest(doc['text'].encode(), doc['id']+'.md'),
                                 'structure', 1200, 150)[0].chunk_id: doc['id']
                  for doc in data['documents']}
    arms = {}
    for arm in compare.ARMS:
        answerable = [(case, records[(case['id'], arm)], labels[case['id']+'|'+arm])
                      for case in data['cases'] if case['kind'] == 'answerable']
        unsupported = [(case, records[(case['id'], arm)], labels[case['id']+'|'+arm])
                       for case in data['cases'] if case['kind'] == 'unsupported']
        if len(answerable) != 8 or len(unsupported) != 4 or any(
            label['factual'] == 'fully_correct' and record['shape'] != 'reply'
            for _, record, label in answerable) or any(
            label['refusal'] == 'proper' and record['shape'] != 'refusal'
            for _, record, label in unsupported):
            raise ValueError('Review labels conflict with saved output shape')
        arm_records = [records[(case['id'], arm)] for case in data['cases']]
        arms[arm] = {
            'answerable_top2_full_reference': sum(set(case['gold_docs']) <= set(record['retrieved_docs'])
                                                  for case, record, _ in answerable),
            'answerable_factual_full': sum(label['factual'] == 'fully_correct'
                                           for _, _, label in answerable),
            'answerable_factual_wrong': sum(label['factual'] == 'incorrect'
                                            for _, _, label in answerable),
            'answerable_no_complete_answer': sum(label['factual'] == 'no_complete_answer'
                                                 for _, _, label in answerable),
            'answerable_fully_correct_and_both_steps_cited': sum(
                label['factual'] == 'fully_correct' and label['citation'] == 'complete'
                for _, _, label in answerable),
            'unsupported_proper_refusal': sum(label['refusal'] == 'proper'
                                              for _, _, label in unsupported),
            'shape_by_kind': {kind: dict(Counter(record['shape'] for case, record, _ in rows))
                              for kind, rows in [('answerable', answerable), ('unsupported', unsupported)]},
            'technical_errors': sum(record['error'] is not None or record['shape'] == 'technical'
                                    for record in arm_records),
            'mean_query_seconds': round(mean(record['wall_seconds'] for record in arm_records), 3),
            'median_query_seconds': round(median(record['wall_seconds'] for record in arm_records), 3),
            'mean_retrieval_seconds': round(mean(record['timings_s'].get('retrieval_total', 0)
                                                  for record in arm_records), 3),
        }
    graph_records = [records[(case['id'], 'graphrag')] for case in data['cases']]
    graph = load(run/'runtime.json')
    result = {'run_lock_sha256': compare.sha(compare.LOCK),
              'source_review_sha256': compare.sha(REVIEW/'codex_judgments.private.json'),
              'population': {'answerable': 8, 'unsupported': 4, 'paired_outputs': 24},
              'arms': arms,
              'paired_factual': {'both_full': sum(
                  labels[case['id']+'|hybrid_rerank']['factual'] == 'fully_correct' and
                  labels[case['id']+'|graphrag']['factual'] == 'fully_correct'
                  for case in data['cases'] if case['kind'] == 'answerable'),
                  'graph_only_full': sum(
                      labels[case['id']+'|hybrid_rerank']['factual'] != 'fully_correct' and
                      labels[case['id']+'|graphrag']['factual'] == 'fully_correct'
                      for case in data['cases'] if case['kind'] == 'answerable'),
                  'rag_only_full': sum(
                      labels[case['id']+'|hybrid_rerank']['factual'] == 'fully_correct' and
                      labels[case['id']+'|graphrag']['factual'] != 'fully_correct'
                      for case in data['cases'] if case['kind'] == 'answerable')},
              'graph_proof': {'entities': graph['graph_stats']['entities'],
                              'attributed_edges': graph['attributed_edges'],
                              'traversal_cases': sum(bool(record['graph_trace_count']) for record in graph_records),
                              'selected_graph_evidence_cases': sum(bool(record['graph_selected_count'])
                                                                   for record in graph_records),
                              'nominal_graph_without_selection': sum(not record['graph_selected_count']
                                                                     for record in graph_records),
                              'relation_path_selected_cases': sum(any(trace['path'].get('paths') and
                                   chunk_docs.get(trace['chunk_id']) in record['graph_selected_docs']
                                                             for trace in record['graph_trace'])
                                                         for record in graph_records),
                              'index_seconds': graph['index_seconds']},
              'evidence_gate_separately_measured': False,
              'grading': 'Codex source review of all 24 synthetic outputs; arm identities seen; not independent blinded adjudication',
              'model_configuration': run_aggregate['configuration']}
    if result['paired_factual']['both_full'] + result['paired_factual']['graph_only_full'] + \
       result['paired_factual']['rag_only_full'] > 8 or \
       any(arms[arm]['answerable_factual_full']+arms[arm]['answerable_factual_wrong']+
           arms[arm]['answerable_no_complete_answer'] != 8 for arm in compare.ARMS):
        raise ValueError('Answerable review totals do not close')
    compare.atomic(REVIEW/'aggregate.json', result)
    print({'reviewed_outputs': 24, 'rag_full_factual': arms['hybrid_rerank']['answerable_factual_full'],
           'graph_full_factual': arms['graphrag']['answerable_factual_full'],
           'proper_unsupported_refusals_each': 4, 'strict_full_citation_each': 0})


if __name__ == '__main__':
    main()
