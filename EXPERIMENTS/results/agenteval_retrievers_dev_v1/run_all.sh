#!/bin/sh
# Rankings, then answers, self-judge and scores for each variant (dev only). Resumable: each step skips finished rows.
set -e
cd "$(dirname "$0")/../../.."
[ -f EXPERIMENTS/data/agenteval-v1-derived/retrievers_dev_v1/rankings.json ] || RAG/CODE/.venv/bin/python EXPERIMENTS/results/agenteval_retrievers_dev_v1/retrieve.py
for v in dense hybrid hybrid_rerank graphrag; do
  VARIANT=$v RAG/CODE/.venv/bin/python EXPERIMENTS/results/agenteval_answers_dev_v1/run.py
  # stop on connection failures (tunnel down) instead of scoring them as answers
  python3 -c "import json,sys; f=[l for l in open('EXPERIMENTS/data/agenteval-v1-derived/answers_dev_v1_$v/raw.jsonl') if json.loads(l)['failure'] in ('ConnectError','ReadTimeout','ReadError','RemoteProtocolError')]; sys.exit(f'{len(f)} connection failures in $v') if f else None"
  VARIANT=$v RAG/CODE/.venv/bin/python EXPERIMENTS/results/agenteval_answers_dev_v1/judge.py
  VARIANT=$v RAG/CODE/.venv/bin/python EXPERIMENTS/results/agenteval_answers_dev_v1/score.py > /dev/null
  echo "variant $v scored"
done
