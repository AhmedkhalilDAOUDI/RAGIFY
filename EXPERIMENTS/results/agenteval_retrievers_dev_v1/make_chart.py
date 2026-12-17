"""Comparison figure: AgentEval dev, six retrieval setups, Simple vs Multi-hop questions.

Run from the repository root with any Python that has matplotlib (nothing is installed by this script):
  python EXPERIMENTS/results/agenteval_retrievers_dev_v1/make_chart.py
Reads only the counts in the six aggregate.json files. Style follows agenteval_answers_dev_v1/make_chart.py.
"""
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
VARIANTS = [('BM25 + title routing (baseline)', HERE.parent / 'agenteval_answers_dev_v1/aggregate.json'),
            ('BM25 plain', HERE / 'bm25_plain/aggregate.json'), ('Dense', HERE / 'dense/aggregate.json'), ('Hybrid', HERE / 'hybrid/aggregate.json'),
            ('Hybrid + reranker', HERE / 'hybrid_rerank/aggregate.json'), ('GraphRAG', HERE / 'graphrag/aggregate.json')]
COLORS = ['#7a7a7a', '#bdbdbd', '#257de0', '#f47230', '#2aa876', '#8e5bd6']
METRICS = [('retrieval_exact_id', 'Retrieval\nexact ID'), ('retrieval_text', 'Retrieval\ntext level'),
           ('evidence_check_passed', 'Evidence check\npassed'), ('answered_correctly_judge', 'Correct\n(self-judge)'),
           ('answered_correctly_contains_gold', 'Correct\n(strict match)')]
TEXT, TEXT2, GRID = '#191919', '#666666', '#e6e6e6'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 9, 'axes.edgecolor': '#bdbdbd', 'axes.labelcolor': TEXT2,
                     'xtick.color': TEXT2, 'ytick.color': TEXT2, 'axes.spines.top': False, 'axes.spines.right': False,
                     'figure.facecolor': 'white', 'axes.facecolor': 'white', 'svg.hashsalt': 'ragify', 'pdf.fonttype': 42})
aggs = [json.loads(p.read_text()) for _, p in VARIANTS]
fig, axes = plt.subplots(2, 1, figsize=(11, 7.6), sharey=True)
w = 0.135
for ax, (key, title) in zip(axes, (('simple', 'Simple RAG questions (one gold passage)'), ('multi_hop', 'Multi-hop RAG questions (two gold passages)'))):
    for vi, (agg, col) in enumerate(zip(aggs, COLORS)):
        for mi, (m, _) in enumerate(METRICS):
            v = agg[key][m]['pct']; x = mi + (vi - 2.5) * w
            ax.bar(x, v, width=w * 0.92, color=col, zorder=2)
            ax.text(x, v + 1.5, f'{v:.0f}', ha='center', va='bottom', color=TEXT, fontsize=6.5)
    ax.set_xticks(range(len(METRICS)), [lbl for _, lbl in METRICS])
    ax.set_title(f"{title}, n = {aggs[0][key]['retrieval_exact_id']['n']}", color=TEXT, fontsize=10.5, loc='left')
    ax.set_ylim(0, 112); ax.set_ylabel('Questions (%)'); ax.yaxis.grid(True, color=GRID, zorder=0); ax.set_axisbelow(True)
handles = [plt.Rectangle((0, 0), 1, 1, color=c) for c in COLORS]
fig.legend(handles, [n for n, _ in VARIANTS], loc='upper center', ncol=6, frameon=False, fontsize=9, bbox_to_anchor=(0.5, 0.965))
fig.suptitle('AgentEval dev: retrieval setups compared', x=0.01, y=0.995, ha='left', color=TEXT, fontsize=12)
fig.text(0.01, 0.005, 'AgentEval Part I, dev split (573). Top 8 passages in every setup. Embeddings all-MiniLM-L6-v2, reranker Qwen3-Reranker-0.6B, '
         'graph extracted by the 9B; all on the RTX desktop.\nAnswers and judge: local Qwen 3.5 9B Uncensored (judge graded its own answers, '
         'likely lenient). Exact ID is the benchmark rule; text level merges word-for-word copies.', fontsize=7, color=TEXT2)
fig.tight_layout(rect=(0, 0.05, 1, 0.93))
for ext in ('png', 'pdf'):
    fig.savefig(HERE / f'fig_agenteval_dev_retrievers.{ext}', dpi=200)
print('saved', HERE / 'fig_agenteval_dev_retrievers.png')
