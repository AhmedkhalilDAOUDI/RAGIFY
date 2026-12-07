"""Reconstruct shown fictional sources and prepare arm-blinded manual review rows."""
from hashlib import sha256
import json
from pathlib import Path

import run
from generation.citations import parse_citations
from generation.context import Candidate, build_context
from ingestion import ingest
from preprocessing.strategies import chunk_document

HERE = Path(__file__).resolve().parent
OUT = HERE / 'results'
REVIEW = HERE / 'review_v1'


def main():
    data, _ = run.validate_lock()
    aggregate = json.loads((OUT/'aggregate.json').read_text())
    if aggregate['lock_sha256'] != run.sha(run.LOCK):
        raise ValueError('Run result does not match the sealed candidate')
    chunks, by_chunk = {}, {}
    for item in data['documents']:
        doc = ingest(item['text'].encode(), item['id']+'.md')
        pieces = chunk_document(doc, 'structure', 1200, 150)
        if len(pieces) != 1:
            raise ValueError('Fixture document no longer yields exactly one chunk')
        piece = pieces[0]
        chunks[item['id']] = Candidate(piece.chunk_id, doc.doc_id, doc.title, piece.page,
                                       ' > '.join(piece.section_path), piece.text, {})
        by_chunk[piece.chunk_id] = item['id']
    rows, key = [], {}
    for case in data['cases']:
        for arm in run.ARMS:
            saved = json.loads((OUT/f"{case['id']}.{arm}.json").read_text())
            if (saved['id'], saved['kind'], saved['arm'], saved['lock_sha256']) != (
                    case['id'], case['kind'], arm, run.sha(run.LOCK)):
                raise ValueError('Case checkpoint does not match the sealed input')
            if saved['retrieved_chunk_ids'] != [chunks[doc].chunk_id for doc in saved['retrieved_docs']]:
                raise ValueError('Retrieved chunk/source binding changed')
            context = build_context([chunks[doc] for doc in saved['retrieved_docs']], 2048)
            shown = [{'number': source.number, 'doc': by_chunk[source.candidate.chunk_id],
                      'chunk_id': source.candidate.chunk_id} for source in context.sources]
            if shown != saved['shown_sources'] or [item.reason for item in context.dropped] != saved['context_dropped']:
                raise ValueError('Reconstructed shown context differs from saved source mapping')
            parsed = parse_citations(saved['answer'], context.sources)
            if [by_chunk[chunk] for chunk in parsed.chunk_ids] != saved['cited_docs'] or \
               parsed.invalid_numbers != saved['invalid_citation_ids']:
                raise ValueError('Citation binding differs from saved result')
            blind = sha256(f"{case['id']}:{arm}:{run.sha(run.LOCK)}".encode()).hexdigest()[:12]
            key[blind] = {'case_id': case['id'], 'arm': arm}
            rows.append({'blind_id': blind, 'kind': case['kind'], 'question': case['question'],
                         'reference_answer': case['answer'], 'reference_docs': case['gold_docs'],
                         'support_spans': case['support_spans'],
                         'unsupported_rationale': case.get('rationale'),
                         'shown_sources': [{'number': source.number, 'doc': by_chunk[source.candidate.chunk_id],
                                           'text': source.candidate.text} for source in context.sources],
                         'response': saved['answer'], 'shape': saved['shape'],
                         'cited_docs': saved['cited_docs'], 'invalid_citation_ids': saved['invalid_citation_ids'],
                         'technical_error': saved['error'] or saved['failure']})
    if len(rows) != 96 or len(key) != 96:
        raise ValueError('Expected 96 unique review rows')
    rows.sort(key=lambda row: row['blind_id'])
    REVIEW.mkdir(mode=0o700, exist_ok=False)
    run.atomic(REVIEW/'rows.private.json', rows)
    run.atomic(REVIEW/'key.private.json', key)
    run.atomic(REVIEW/'labels.template.json', [{'blind_id': row['blind_id'], 'factual': None,
               'grounding': None, 'citation': None, 'citation_issues': [],
               'refusal': None, 'reason': None} for row in rows])
    run.atomic(REVIEW/'metadata.json', {'lock_sha256': run.sha(run.LOCK),
               'aggregate_sha256': run.sha(OUT/'aggregate.json'), 'rows': 96,
               'source_bindings_verified': 96, 'review_status': 'pending'})
    print({'blinded_rows': 96, 'source_bindings_verified': 96, 'manual_grades': 0})


if __name__ == '__main__':
    main()
