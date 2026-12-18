"""Figures for the MultiHop-RAG C5 vs C6 local test run (retrieval on 2,105 questions, answers on 400).

Run from the repository root with any Python that has matplotlib (nothing is installed by this script):
  python EXPERIMENTS/results/mhrag_c5_vs_c6_test_local_v1/make_charts.py
Reads only test/aggregate.json, test/paired_stats.json and test_gen/gen_aggregate.json.
Style follows agenteval_retrievers_dev_v1/make_chart.py.
"""
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
agg = json.loads((HERE / 'test/aggregate.json').read_text())
paired = json.loads((HERE / 'test/paired_stats.json').read_text())
gen = json.loads((HERE / 'test_gen/gen_aggregate.json').read_text())

ARMS = [('hybrid', 'Hybrid (no reranker)'), ('hybrid_rerank', 'C5: hybrid + reranker'), ('graphrag', 'C6: C5 + graph')]
COLORS = {'hybrid': '#bdbdbd', 'hybrid_rerank': '#2aa876', 'graphrag': '#8e5bd6'}
METRICS = [('recall@8', 'Recall@8'), ('ndcg@8', 'nDCG@8'), ('hit@8', 'Hit@8'), ('mrr', 'MRR@8')]
TYPES = [('comparison_query', 'Comparison'), ('inference_query', 'Inference'), ('temporal_query', 'Temporal')]
TEXT, TEXT2, GRID = '#191919', '#666666', '#e6e6e6'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 9, 'axes.edgecolor': '#bdbdbd', 'axes.labelcolor': TEXT2,
                     'xtick.color': TEXT2, 'ytick.color': TEXT2, 'axes.spines.top': False, 'axes.spines.right': False,
                     'figure.facecolor': 'white', 'axes.facecolor': 'white', 'svg.hashsalt': 'ragify', 'pdf.fonttype': 42})
FOOT = ('Local models on the RTX desktop: embeddings all-MiniLM-L6-v2, reranker Qwen3-Reranker-0.6B, answers Qwen 3.5 9B Uncensored '
        '(temperature 0). Graph: 15 Dec DeepSeek extraction, read only.\nNot comparable with the hosted NVIDIA run '
        '(C5 Recall@8 0.826 there). Error bars: 95% bootstrap CIs (10,000 resamples, seed 20261202).')


def fmt_p(p):
    return '< 0.001' if p < 0.001 else f'{p:.3f}'


def save(fig, stem):
    for ext in ('png', 'pdf'):
        fig.savefig(HERE / f'{stem}.{ext}', dpi=200)
    print('saved', HERE / f'{stem}.png')


# Figure 1: retrieval, three arms with CIs, and C6 - C5 by question type
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.8), gridspec_kw={'width_ratios': [1.35, 1]})
w = 0.26
for ai, (arm, label) in enumerate(ARMS):
    for mi, (m, _) in enumerate(METRICS):
        d = agg['arms'][arm][m]; x = mi + (ai - 1) * w
        lo, hi = d['ci95']
        ax1.bar(x, d['mean'], width=w * 0.92, color=COLORS[arm], zorder=2, label=label if mi == 0 else None)
        ax1.errorbar(x, d['mean'], yerr=[[d['mean'] - lo], [hi - d['mean']]], color=TEXT, lw=0.8, capsize=2, zorder=3)
        ax1.text(x, hi + 0.012, f"{d['mean']:.3f}", ha='center', va='bottom', color=TEXT, fontsize=6.5)
ax1.set_xticks(range(len(METRICS)), [lbl for _, lbl in METRICS])
ax1.set_ylim(0.5, 1.1); ax1.set_ylabel('Mean over questions (axis starts at 0.5)')
ax1.yaxis.grid(True, color=GRID, zorder=0); ax1.set_axisbelow(True)
ax1.set_title(f"Retrieval, document level, n = {agg['questions']} test questions", color=TEXT, fontsize=10.5, loc='left')
ax1.legend(frameon=False, fontsize=8, loc='upper left', ncol=3)

rows = [('Overall', paired['overall'])] + [(lbl, paired['by_type'][t]) for t, lbl in TYPES]
for mi, (m, mlabel, col) in enumerate((('recall@8', 'Recall@8', '#8e5bd6'), ('ndcg@8', 'nDCG@8', '#c4a8ea'))):
    for ri, (rlabel, block) in enumerate(rows):
        d = block[m]; y = ri + (mi - 0.5) * 0.34
        lo, hi = d['diff_ci95']
        ax2.barh(y, d['diff'], height=0.3, color=col, zorder=2, label=mlabel if ri == 0 else None)
        ax2.errorbar(d['diff'], y, xerr=[[d['diff'] - lo], [hi - d['diff']]], color=TEXT, lw=0.8, capsize=2, zorder=3)
        ax2.text(lo - 0.001, y, f"{d['diff']:+.3f}  (Holm p {fmt_p(d['p_holm'])})", ha='right', va='center', color=TEXT, fontsize=6.5)
ax2.set_yticks(range(len(rows)), [f"{lbl}\nn = {b['recall@8']['n']}" for lbl, b in rows])
ax2.invert_yaxis(); ax2.axvline(0, color=TEXT2, lw=0.8)
ax2.set_xlim(-0.075, 0.006); ax2.set_xlabel('C6 minus C5 (negative: graph is worse)')
ax2.xaxis.grid(True, color=GRID, zorder=0); ax2.set_axisbelow(True)
ax2.set_title('Paired difference, C6 − C5', color=TEXT, fontsize=10.5, loc='left')
ax2.legend(frameon=False, fontsize=8, loc='lower left')
fig.suptitle('MultiHop-RAG test split: adding the graph (C6) lowers retrieval versus C5', x=0.01, y=0.995, ha='left', color=TEXT, fontsize=12)
fig.text(0.01, 0.005, FOOT, fontsize=7, color=TEXT2)
fig.tight_layout(rect=(0, 0.07, 1, 0.95))
save(fig, 'fig_mhrag_c5_c6_retrieval')

# Figure 2: answers, C5 vs C6 on the 400 test_gen questions
c5, c6 = gen['arms']['hybrid_rerank'], gen['arms']['graphrag']
pa, pn = gen['paired']['answerable'], gen['paired']['null']
groups = [(f"Correct answers\n(answerable, n = {c5['answerable']['n']})", c5['answerable']['correct'], c6['answerable']['correct'], c5['answerable']['n'])]
groups += [(f"{lbl}\n(n = {c5['accuracy_by_type'][t]['n']})", c5['accuracy_by_type'][t]['correct'], c6['accuracy_by_type'][t]['correct'],
            c5['accuracy_by_type'][t]['n']) for t, lbl in TYPES]
groups += [(f"Correct abstentions\n(no answer exists, n = {c5['null']['n']})", c5['null']['correct_abstentions'], c6['null']['correct_abstentions'], c5['null']['n'])]
fig, ax = plt.subplots(figsize=(11, 4.6))
w = 0.36
for gi, (lbl, v5, v6, n) in enumerate(groups):
    for k, (v, arm) in enumerate(((v5, 'hybrid_rerank'), (v6, 'graphrag'))):
        x = gi + (k - 0.5) * w; pct = 100 * v / n
        ax.bar(x, pct, width=w * 0.92, color=COLORS[arm], zorder=2, label=dict(ARMS)[arm] if gi == 0 else None)
        ax.text(x, pct + 1.2, f'{v}/{n}', ha='center', va='bottom', color=TEXT, fontsize=7)
ax.set_xticks(range(len(groups)), [g[0] for g in groups])
ax.set_ylim(0, 112); ax.set_ylabel('Questions (%)')
ax.yaxis.grid(True, color=GRID, zorder=0); ax.set_axisbelow(True)
ax.legend(frameon=False, fontsize=8, loc='upper right', ncol=2)
ax.set_title(f"Answers on {gen['questions']} stratified test questions. Exact McNemar: answerable p = {pa['mcnemar_exact_p']:.2f} "
             f"(C6 only {pa['c6_only_correct']}, C5 only {pa['c5_only_correct']}); "
             f"abstentions p = {pn['mcnemar_exact_p']:.2f} (C6 only {pn['c6_only_abstained']}, C5 only {pn['c5_only_abstained']})",
             color=TEXT, fontsize=9, loc='left')
fig.suptitle('MultiHop-RAG test split: no significant answer difference between C5 and C6', x=0.01, y=0.995, ha='left', color=TEXT, fontsize=12)
fig.text(0.01, 0.005, FOOT.split(' Error bars')[0] + f"\nAnswers that ran out of tokens count as wrong (C5 {c5['technical_failures_by_kind'].get('token_budget', 0)}, "
         f"C6 {c6['technical_failures_by_kind'].get('token_budget', 0)} of 400). No answerable question was refused by either arm.", fontsize=7, color=TEXT2)
fig.tight_layout(rect=(0, 0.09, 1, 0.95))
save(fig, 'fig_mhrag_c5_c6_answers')
