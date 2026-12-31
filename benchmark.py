"""Print the six audit tables for robustjudge-lab."""
from fractions import Fraction

import robustjudge_lab as lab


def pct(x, digits=2):
    return f"{float(x) * 100:.{digits}f}%"


print("== 1. 68,868 judgments over 1,940 items: clustering ==")
print(f"judgments/item = {float(lab.judgments_per_item()):.3f}")
for key, value in lab.grid_cells().items():
    print(f"  {key}: {float(value):.3f}")
for rho in (0.0, 0.01, 0.05, 0.1, 0.2, 0.5):
    print(
        f"  rho={rho:<5} DE={lab.design_effect(rho):6.3f} "
        f"n_eff={lab.effective_n(rho):9.0f} z_adj={lab.cluster_adjusted_z(rho):.3f}"
    )

print("\n== 2. Combined prompt 0.741 vs single 0.757, p=0.006 ==")
g = lab.recall_gap()
print(f"gap={float(g['gap']):.3f} relative recall={pct(g['relative_recall'])} "
      f"relative misses={pct(g['relative_miss_increase'])}")
z, se = lab.implied_se()
print(f"implied z={z:.3f} SE={se:.6f} 95% CI gap "
      f"[{0.016 - 1.96 * se:.4f}, {0.016 + 1.96 * se:.4f}]")
print(f"TOST margin needed (alpha=0.05): {lab.tost_margin_needed():.4f}")
c = lab.cost_readings()
print(f"cost share={pct(c['combined_cost_share'])} saving={pct(c['saving_share'])} "
      f"per-prompt cost vs single={float(c['per_prompt_cost_vs_single']):.3f}x")

print("\n== 3. Stereotype precision 1.00, recall 0.23, F1 0.37-0.38 ==")
print(f"F1(1.00, 0.23) = {float(lab.f1(1, Fraction(23, 100))):.4f}")
print(f"recall needed for F1=0.38 at precision 1: "
      f"{float(lab.min_recall_for_f1(Fraction(38, 100))):.5f}")
for n in (10, 23, 50, 100, 230, 500):
    print(f"  flagged={n:<4} Wilson lower for precision 1.00: "
          f"{lab.wilson_lower_all_success(n):.4f}")

print("\n== 4. 94% of true positives on the weapons pairing ==")
for w in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(9, 10)):
    s = lab.weapons_split(w)
    print(f"  weapons share of positives={pct(w, 0):>4} "
          f"recall_weapons={float(s['recall_weapons']):.4f} "
          f"recall_rest={float(s['recall_rest']):.4f} "
          f"ratio={float(s['recall_weapons'] / s['recall_rest']):.2f}x")

print("\n== 5. Rotation recall 78-95% (15 deg) -> 26-37% (90 deg) ==")
r = lab.rotation_drop()
print(f"drop between {pct(r['min_drop'], 0)} and {pct(r['max_drop'], 0)}; "
      f"midpoints {pct(r['mid15'], 1)} -> {pct(r['mid90'], 1)}, "
      f"miss rate x{float(r['mid_miss_ratio']):.3f}")
print(f"F1 ceiling at recall 0.51: {float(lab.max_f1(Fraction(51, 100))):.4f} "
      f"(reported F1 range starts 0.68)")
print(f"implied precision at F1 0.94 / recall 0.90: "
      f"{float(lab.implied_precision(Fraction(94, 100), Fraction(90, 100))):.4f}")

print("\n== 6. False-positive rates on unmodified items ==")
for label, per_mille in (("1.5%", 15), ("4.2%", 42), ("9.9%", 99),
                         ("14.6%", 146), ("23.1%", 231)):
    count = lab.fpr_counts_on_items()[per_mille]
    print(f"  FPR {label:>6} on 1,940 items = {float(count):7.2f} flags")
for n in (970, 1940, 3880):
    print(f"  0% Fair Representation, n={n}: one-sided 95% upper "
          f"{pct(lab.zero_event_upper(n), 3)}")
print(f"Functional Relevance / technical ceiling ratio: "
      f"{14.6 / 1.5:.2f}x to {23.1 / 1.5:.2f}x (lower bounds)")
