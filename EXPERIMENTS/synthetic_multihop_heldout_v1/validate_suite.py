"""Structural validation only: never performs retrieval or reads model outputs."""
from collections import Counter
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
PILOT = HERE.parent / 'synthetic_multihop_v1' / 'fixture.json'


def tokens(text):
    return set(re.findall(r'\w+', text.casefold()))


def main():
    data = json.loads((HERE/'fixture.json').read_text())
    docs = {doc['id']: doc['text'] for doc in data['documents']}
    cases = data['cases']
    kinds = Counter(case['kind'] for case in cases)
    if len(docs) != 80 or len(data['documents']) != 80 or len(cases) != 48 or \
       len({case['id'] for case in cases}) != 48 or kinds != {
           'answerable_multihop': 30, 'answerable_single': 8, 'unsupported': 10}:
        raise ValueError('Held-out population differs from protocol')
    seen_questions = set()
    for case in cases:
        question = ' '.join(case['question'].casefold().split())
        if question in seen_questions:
            raise ValueError('Duplicate held-out question')
        seen_questions.add(question)
        gold = case['gold_docs']
        spans = case['support_spans']
        if case['kind'] == 'answerable_multihop':
            if len(gold) != 2 or len(spans) != 2:
                raise ValueError('Two-document case lacks both references')
            left, right = (docs[doc] for doc in gold)
            if case['bridge'] not in left or case['bridge'] not in right or \
               case['answer'].casefold() in left.casefold() or \
               case['answer'].casefold() not in right.casefold():
                raise ValueError('Join or expected fact is not isolated to its second source')
        elif case['kind'] == 'answerable_single':
            if len(gold) != 1 or len(spans) != 1 or \
               case['answer'].casefold() not in docs[gold[0]].casefold():
                raise ValueError('Single-source reference missing')
        else:
            if gold or spans or case['answer'] is not None or \
               not case['rationale'] or not all(doc in docs for doc in case['related_docs']):
                raise ValueError('Unsupported reference or rationale invalid')
        if any(span['doc'] not in gold or span['text'] not in docs[span['doc']] for span in spans):
            raise ValueError('Literal support span missing from frozen source')
    old = json.loads(PILOT.read_text())['cases']
    if seen_questions & {' '.join(case['question'].casefold().split()) for case in old}:
        raise ValueError('Exact pilot question reused')
    similarity = max(len(tokens(new['question']) & tokens(previous['question'])) /
                     len(tokens(new['question']) | tokens(previous['question']))
                     for new in cases for previous in old)
    within = max(len(tokens(left['question']) & tokens(right['question'])) /
                 len(tokens(left['question']) | tokens(right['question']))
                 for index, left in enumerate(cases) for right in cases[index + 1:])
    if similarity >= 0.85:
        raise ValueError('Held-out question too similar to pilot')
    if within >= 0.85:
        raise ValueError('Held-out question duplicates another case')
    print({'documents': 80, 'multihop': 30, 'single_source': 8, 'unsupported': 10,
           'max_pilot_question_token_overlap': round(similarity, 3),
           'max_within_suite_question_token_overlap': round(within, 3), 'model_outputs_read': 0})


if __name__ == '__main__':
    main()
