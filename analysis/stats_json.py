import json
import numpy as np
from scipy import stats

# Multi-Agent (N=10)
ma_structural = [10.0, 10.0, 10.0, 10.0, 10.0, 10.0, 10.0, 10.0, 10.0, 10.0]
ma_sem_sim = [0.694, 0.702, 0.666, 0.709, 0.678, 0.692, 0.676, 0.681, 0.716, 0.729]
ma_rouge1 = [0.022, 0.023, 0.021, 0.022, 0.019, 0.021, 0.020, 0.020, 0.020, 0.021]
ma_llm_overall = [8.0, 8.0, 8.0, 8.3, 8.0, 8.3, 8.4, 8.3, 8.5, 8.0]
ma_llm_quality = [7.5, 7.5, 7.5, 8.0, 7.5, 8.0, 8.5, 8.0, 8.5, 8.0]
ma_llm_orig = [8.0, 8.0, 8.0, 9.0, 8.0, 9.0, 8.0, 9.0, 9.0, 9.0]
ma_gt_sem = [0.598, 0.602, 0.590, 0.670, 0.644, 0.646, 0.566, 0.660, 0.656, 0.637]
ma_gt_r1 = [0.334, 0.300, 0.336, 0.371, 0.352, 0.360, 0.323, 0.344, 0.377, 0.336]
ma_gt_bm = [0.495, 0.495, 0.495, 0.583, 0.583, 0.495, 0.495, 0.495, 0.445, 0.545]
ma_gt_tj = [0.025, 0.059, 0.059, 0.079, 0.103, 0.000, 0.025, 0.079, 0.139, 0.139]

# Single-Agent (N=10)
sa_structural = [10.0, 10.0, 10.0, 10.0, 10.0, 5.83, 6.67, 6.67, 10.0, 9.17]
sa_sem_sim = [0.716, 0.709, 0.725, 0.687, 0.652, 0.686, 0.683, 0.715, 0.687, 0.706]
sa_rouge1 = [0.011, 0.011, 0.011, 0.014, 0.012, 0.015, 0.012, 0.012, 0.010, 0.011]
sa_llm_overall = [8.1, 7.8, 7.7, 7.75]
sa_llm_quality = [7.0, 7.5, 7.5, 7.5]
sa_llm_orig = [8.5, 8.0, 8.0, 8.0]
sa_gt_sem = [0.687, 0.646, 0.687, 0.594, 0.556, 0.594, 0.604, 0.636, 0.587, 0.613]
sa_gt_r1 = [0.376, 0.355, 0.375, 0.341, 0.314, 0.323, 0.360, 0.360, 0.382, 0.375]
sa_gt_bm = [0.595, 0.548, 0.633, 0.645, 0.595, 0.562, 0.646, 0.533, 0.745, 0.779]
sa_gt_tj = [0.130, 0.000, 0.083, 0.000, 0.083, 0.000, 0.040, 0.000, 0.040, 0.083]

def test(name, ma, sa):
    ma, sa = np.array(ma), np.array(sa)
    if np.std(ma)==0 and np.std(sa)==0 and np.mean(ma)==np.mean(sa):
        return {"name": name, "skip": True}
    U, p = stats.mannwhitneyu(ma, sa, alternative='two-sided')
    r = 1 - (2*U)/(len(ma)*len(sa))
    sig = "***" if p<0.001 else "**" if p<0.01 else "*" if p<0.05 else "ns"
    return {"name": name, "U": round(float(U),1), "p": round(float(p),4),
            "r": round(float(r),3), "sig": sig, "n_ma": len(ma), "n_sa": len(sa)}

results = [
    test("Structural Compliance", ma_structural, sa_structural),
    test("Semantic Similarity", ma_sem_sim, sa_sem_sim),
    test("ROUGE-1", ma_rouge1, sa_rouge1),
    test("LLM Overall", ma_llm_overall, sa_llm_overall),
    test("LLM Quality", ma_llm_quality, sa_llm_quality),
    test("LLM Originality", ma_llm_orig, sa_llm_orig),
    test("GT Semantic Sim", ma_gt_sem, sa_gt_sem),
    test("GT ROUGE-1", ma_gt_r1, sa_gt_r1),
    test("GT Blooms Match", ma_gt_bm, sa_gt_bm),
    test("GT Topic Jaccard", ma_gt_tj, sa_gt_tj),
]

print(json.dumps(results, indent=2))
