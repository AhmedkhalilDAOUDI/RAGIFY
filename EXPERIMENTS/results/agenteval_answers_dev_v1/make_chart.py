"""Thesis figure: AgentEval dev, retrieval / evidence check / correct answers, Simple RAG vs Multi-hop RAG.

Run from the repository root:
  UV_OFFLINE=1 uv run --no-project --with matplotlib python EXPERIMENTS/results/agenteval_answers_dev_v1/make_chart.py
Reads only aggregate.json (counts). Style follows EXPERIMENTS/charts/make_charts.py.
Retrieval differs between the two scorings (exact passage ID vs text level, identical copies merged), so it gets two
bars. The evidence check and answer correctness do not depend on passage IDs, so each gets one bar, marked as the same
for both scorings. Error bars: Wilson 95% intervals.
"""
import json, math
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
S1, S2, S3 = '#257de0', '#f47230', '#7a7a7a'
TEXT, TEXT2, GRID = '#191919', '#666666', '#e6e6e6'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'axes.edgecolor': '#bdbdbd', 'axes.labelcolor': TEXT2,
                     'xtick.color': TEXT2, 'ytick.color': TEXT2, 'axes.spines.top': False, 'axes.spines.right': False,
                     'figure.facecolor': 'white', 'axes.facecolor': 'white', 'svg.hashsalt': 'ragify', 'pdf.fonttype': 42})


def wilson(k, n, z=1.959963984540054):
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return 100 * (c - h), 100 * (c + h)


agg = json.loads((HERE / 'aggregate.json').read_text())
assert agg['all']['retrieval_exact_id']['count'] == 239 and agg['all']['answered_correctly_judge'], 'run judge.py and score.py first'
fig, axes = plt.subplots(1, 2, figsize=(10, 4.4), sharey=True)
for ax, (key, title) in zip(axes, (('simple', 'Simple RAG (one gold passage)'), ('multi_hop', 'Multi-hop RAG (two gold passages)'))):
    t = agg[key]; n = t['retrieval_exact_id']['n']
    bars = [  # (x, metric entry, colour)
        (0 - 0.2, t['retrieval_exact_id'], S1), (0 + 0.2, t['retrieval_text'], S2),
        (1, t['evidence_check_passed'], S3), (2, t['answered_correctly_judge'], S3)]
    for x, m, col in bars:
        lo, hi = wilson(m['count'], m['n'])
        ax.bar(x, m['pct'], width=0.38, color=col, zorder=2)
        ax.errorbar(x, m['pct'], yerr=[[max(0, m['pct'] - lo)], [max(0, hi - m['pct'])]], fmt='none', ecolor=TEXT2, capsize=3, lw=1, zorder=3)
        ax.text(x, hi + 2, f"{m['pct']:.1f}%", ha='center', va='bottom', color=TEXT, fontsize=9)
    s = t['answered_correctly_contains_gold']
    ax.text(2, 4, f"strict\nmatch\n{s['pct']:.1f}%", ha='center', va='bottom', color='white', fontsize=7.5)
    ax.set_xticks([0, 1, 2], ['Retrieval\n(all gold in top 8)', 'Evidence check\npassed', 'Correct answers\n(local self-judge)'])
    ax.set_title(f'{title}, n = {n}', color=TEXT, fontsize=10.5, loc='left')
    ax.set_ylim(0, 112); ax.yaxis.grid(True, color=GRID, zorder=0); ax.set_axisbelow(True)
axes[0].set_ylabel('Questions (%)')
handles = [plt.Rectangle((0, 0), 1, 1, color=c) for c in (S1, S2, S3)]
fig.legend(handles, ['Exact passage ID (official)', 'Text level (identical copies merged)', 'Same for both scorings'],
           loc='upper center', ncol=3, frameon=False, fontsize=9, bbox_to_anchor=(0.5, 0.95))
fig.text(0.01, 0.005, 'AgentEval Part I, dev split (573). Retrieval: BM25 + neighbour expansion + title routing, top 8 (no embeddings, reranker or graph).\n'
         'Answers and judge: local Qwen 3.5 9B '
         'Uncensored (judge graded its own answers). Wilson 95% bars.', fontsize=7, color=TEXT2)
fig.suptitle('BM25 retrieval: AgentEval dev, Simple vs Multi-hop questions', x=0.01, y=0.995, ha='left', color=TEXT, fontsize=12)
fig.tight_layout(rect=(0, 0.08, 1, 0.9))
for ext in ('png', 'pdf'):
    fig.savefig(HERE / f'fig_agenteval_dev_three_metrics.{ext}', dpi=200)
print('saved', HERE / 'fig_agenteval_dev_three_metrics.png')
