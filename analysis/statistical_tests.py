"""
Statistical Significance Tests for Research Paper
Computes Mann-Whitney U tests and rank-biserial effect sizes
for multi-agent vs single-agent experimental comparisons.
"""

import os
import sys
import numpy as np
from scipy import stats

# =============================================================================
# Data from Appendix B
# =============================================================================

# Multi-Agent runs (N=10)
ma_structural = [10.0, 10.0, 10.0, 10.0, 10.0, 10.0, 10.0, 10.0, 10.0, 10.0]
ma_sem_sim    = [0.694, 0.702, 0.666, 0.709, 0.678, 0.692, 0.676, 0.681, 0.716, 0.729]
ma_rouge1     = [0.022, 0.023, 0.021, 0.022, 0.019, 0.021, 0.020, 0.020, 0.020, 0.021]
ma_blooms     = [10.0, 10.0, 10.0, 10.0, 10.0, 10.0, 10.0, 10.0, 10.0, 10.0]

# LLM scores - all 10 MA runs have scores
ma_llm_overall = [8.0, 8.0, 8.0, 8.3, 8.0, 8.3, 8.4, 8.3, 8.5, 8.0]
ma_llm_quality = [7.5, 7.5, 7.5, 8.0, 7.5, 8.0, 8.5, 8.0, 8.5, 8.0]
ma_llm_orig    = [8.0, 8.0, 8.0, 9.0, 8.0, 9.0, 8.0, 9.0, 9.0, 9.0]

# Single-Agent runs (N=10)
sa_structural = [10.0, 10.0, 10.0, 10.0, 10.0, 5.83, 6.67, 6.67, 10.0, 9.17]
sa_sem_sim    = [0.716, 0.709, 0.725, 0.687, 0.652, 0.686, 0.683, 0.715, 0.687, 0.706]
sa_rouge1     = [0.011, 0.011, 0.011, 0.014, 0.012, 0.015, 0.012, 0.012, 0.010, 0.011]
sa_blooms     = [10.0, 10.0, 10.0, 10.0, 10.0, 10.0, 10.0, 10.0, 10.0, 10.0]

# LLM scores - only 4 SA runs have scores (SA-7, SA-8, SA-9, SA-10)
sa_llm_overall = [8.1, 7.8, 7.7, 7.75]
sa_llm_quality = [7.0, 7.5, 7.5, 7.5]
sa_llm_orig    = [8.5, 8.0, 8.0, 8.0]

# Ground Truth comparison data (N=10 each)
ma_gt_sem_sim = [0.598, 0.602, 0.590, 0.670, 0.644, 0.646, 0.566, 0.660, 0.656, 0.637]
sa_gt_sem_sim = [0.687, 0.646, 0.687, 0.594, 0.556, 0.594, 0.604, 0.636, 0.587, 0.613]

ma_gt_rouge1 = [0.334, 0.300, 0.336, 0.371, 0.352, 0.360, 0.323, 0.344, 0.377, 0.336]
sa_gt_rouge1 = [0.376, 0.355, 0.375, 0.341, 0.314, 0.323, 0.360, 0.360, 0.382, 0.375]

ma_gt_blooms_match = [0.495, 0.495, 0.495, 0.583, 0.583, 0.495, 0.495, 0.495, 0.445, 0.545]
sa_gt_blooms_match = [0.595, 0.548, 0.633, 0.645, 0.595, 0.562, 0.646, 0.533, 0.745, 0.779]

ma_gt_topic_jaccard = [0.025, 0.059, 0.059, 0.079, 0.103, 0.000, 0.025, 0.079, 0.139, 0.139]
sa_gt_topic_jaccard = [0.130, 0.000, 0.083, 0.000, 0.083, 0.000, 0.040, 0.000, 0.040, 0.083]


def rank_biserial(U, n1, n2):
    """Compute rank-biserial correlation as effect size for Mann-Whitney U."""
    return 1 - (2 * U) / (n1 * n2)


def interpret_effect(r):
    """Interpret effect size magnitude."""
    r_abs = abs(r)
    if r_abs < 0.1:
        return "negligible"
    elif r_abs < 0.3:
        return "small"
    elif r_abs < 0.5:
        return "medium"
    else:
        return "large"


def run_test(name, ma_data, sa_data):
    """Run Mann-Whitney U test and report results."""
    ma = np.array(ma_data)
    sa = np.array(sa_data)
    
    # Check if arrays are identical (e.g., Bloom's)
    if np.std(ma) == 0 and np.std(sa) == 0 and np.mean(ma) == np.mean(sa):
        print(f"\n{'='*60}")
        print(f"  {name}")
        print(f"  MA: mean={np.mean(ma):.3f}, SD={np.std(ma, ddof=1):.3f}, N={len(ma)}")
        print(f"  SA: mean={np.mean(sa):.3f}, SD={np.std(sa, ddof=1):.3f}, N={len(sa)}")
        print(f"  Result: IDENTICAL — no test needed")
        return None
    
    # Mann-Whitney U test (two-tailed)
    U_stat, p_value = stats.mannwhitneyu(ma, sa, alternative='two-sided')
    
    n1, n2 = len(ma), len(sa)
    r = rank_biserial(U_stat, n1, n2)
    
    # Significance
    if p_value < 0.001:
        sig = "***"
    elif p_value < 0.01:
        sig = "**"
    elif p_value < 0.05:
        sig = "*"
    else:
        sig = "ns"
    
    print(f"\n{'='*60}")
    print(f"  {name}")
    print(f"  MA: mean={np.mean(ma):.3f}, SD={np.std(ma, ddof=1):.3f}, N={len(ma)}")
    print(f"  SA: mean={np.mean(sa):.3f}, SD={np.std(sa, ddof=1):.3f}, N={len(sa)}")
    print(f"  U = {U_stat:.1f}, p = {p_value:.4f} {sig}")
    print(f"  Effect size (r) = {r:.3f} ({interpret_effect(r)})")
    
    return {"name": name, "U": U_stat, "p": p_value, "r": r, "sig": sig}


# =============================================================================
# Run all tests — output to file
# =============================================================================
output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "stats_results.md")
f = open(output_path, "w", encoding="utf-8")
original_stdout = sys.stdout
sys.stdout = f

print("# Statistical Significance Test Results")
print()
print("Mann-Whitney U test (two-tailed, alpha = 0.05)")
print()

print("## Core Metrics (N=10 vs N=10)")
results = []
results.append(run_test("Bloom's Coverage", ma_blooms, sa_blooms))
results.append(run_test("Structural Compliance", ma_structural, sa_structural))
results.append(run_test("Semantic Similarity (Past Papers)", ma_sem_sim, sa_sem_sim))
results.append(run_test("ROUGE-1 (Past Papers)", ma_rouge1, sa_rouge1))

print()
print("## LLM Scores (N=10 vs N=4)")
print()
print("Note: Unequal sample sizes; interpret with caution")
results.append(run_test("LLM Overall Score", ma_llm_overall, sa_llm_overall))
results.append(run_test("LLM Quality Score", ma_llm_quality, sa_llm_quality))
results.append(run_test("LLM Originality Score", ma_llm_orig, sa_llm_orig))

print()
print("## Ground Truth Metrics (N=10 vs N=10)")
results.append(run_test("GT Semantic Similarity", ma_gt_sem_sim, sa_gt_sem_sim))
results.append(run_test("GT ROUGE-1", ma_gt_rouge1, sa_gt_rouge1))
results.append(run_test("GT Bloom's Match", ma_gt_blooms_match, sa_gt_blooms_match))
results.append(run_test("GT Topic Jaccard", ma_gt_topic_jaccard, sa_gt_topic_jaccard))

# Summary table
print()
print()
print("## Summary Table")
print()
print(f"| {'Metric':<35} | {'U':>6} | {'p':>8} | {'Sig':>4} | {'r':>7} | {'Effect':>10} |")
print(f"|{'-'*37}|{'-'*8}|{'-'*10}|{'-'*6}|{'-'*9}|{'-'*12}|")
for r in results:
    if r is not None:
        print(f"| {r['name']:<35} | {r['U']:>6.1f} | {r['p']:>8.4f} | {r['sig']:>4} | {r['r']:>7.3f} | {interpret_effect(r['r']):>10} |")
    else:
        print(f"| {'(identical - no test)':<35} | {'-':>6} | {'-':>8} | {'-':>4} | {'-':>7} | {'-':>10} |")

print()
print("Significance: * p < 0.05, ** p < 0.01, *** p < 0.001, ns = not significant")
print()
print("Effect size (r): rank-biserial correlation")

sys.stdout = original_stdout
f.close()

print(f"Results written to: {output_path}")
