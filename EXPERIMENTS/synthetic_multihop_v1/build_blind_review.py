"""Create arm-blinded local review rows from the sealed fictional comparison."""
from hashlib import sha256
import json
from pathlib import Path

import compare
from generation.citations import parse_citations
from generation.context import Candidate, build_context
from ingestion import ingest
from preprocessing.strategies import chunk_document

HERE = Path(__file__).resolve().parent
DEST = HERE / 'review_v1'


def write(path, value):
    if path.exists():
        raise FileExistsError(path.name)
    compare.atomic(path, value)


def main():
    data, _ = compare.validate_lock()
    result_dir = HERE / 'results'
    aggregate = json.loads((result_dir / 'aggregate.json').read_text())
    if aggregate['lock_sha256'] != compare.sha(compare.LOCK):
        raise ValueError('Comparison results do not match the run lock')
    docs = {}
    by_chunk = {}
    for item in data['documents']:
        parsed = ingest(item['text'].encode(), item['id']+'.md')
        chunks = chunk_document(parsed, 'structure', 1200, 150)
        if len(chunks) != 1:
            raise ValueError('Source reconstruction is not one chunk per document')
        chunk = chunks[0]
        docs[item['id']] = Candidate(chunk.chunk_id, parsed.doc_id, parsed.title,
                                     chunk.page, ' > '.join(chunk.section_path), chunk.text, {})
        by_chunk[chunk.chunk_id] = item['id']
    rows, key = [], {}
    for case in data['cases']:
        for arm in compare.ARMS:
            record = json.loads((result_dir / f"{case['id']}.{arm}.json").read_text())
            if (record['id'], record['kind'], record['arm']) != (case['id'], case['kind'], arm):
                raise ValueError('Saved case identity differs from fixture')
            context = build_context([docs[doc] for doc in record['retrieved_docs']], 2048)
            if context.dropped or len(context.sources) != len(record['retrieved_docs']):
                raise ValueError('Reconstructed evidence was dropped')
            citations = parse_citations(record['answer'], context.sources)
            if [by_chunk[x] for x in citations.chunk_ids] != record['cited_docs'] or \
               citations.invalid_numbers != record['invalid_citation_ids']:
                raise ValueError('Citation/source binding differs from saved output')
            blind_id = sha256(f"{case['id']}:{arm}:{aggregate['lock_sha256']}".encode()).hexdigest()[:12]
            key[blind_id] = {'case_id': case['id'], 'arm': arm}
            rows.append({'blind_id': blind_id, 'kind': case['kind'],
                         'question': case['question'], 'reference_answer': case['answer'],
                         'reference_docs': case['gold_docs'],
                         'shown_sources': [{'number': s.number, 'doc': by_chunk[s.candidate.chunk_id],
                                           'text': s.candidate.text} for s in context.sources],
                         'response': record['answer'], 'shape': record['shape'],
                         'cited_docs': record['cited_docs'], 'invalid_citation_ids': record['invalid_citation_ids'],
                         'error': record['error']})
    if len(rows) != 24 or len(key) != 24:
        raise ValueError('Expected 24 unique blinded arm rows')
    rows.sort(key=lambda item: item['blind_id'])
    write(DEST/'rows.private.json', rows)
    write(DEST/'key.private.json', key)
    write(DEST/'metadata.json', {'lock_sha256': compare.sha(compare.LOCK),
                                 'aggregate_sha256': compare.sha(result_dir/'aggregate.json'),
                                 'rows': len(rows), 'citation_bindings_verified': len(rows),
                                 'context_drops': 0, 'semantic_review': 'pending'})
    print({'blinded_rows': len(rows), 'citation_bindings_verified': len(rows), 'context_drops': 0})


if __name__ == '__main__':
    main()
