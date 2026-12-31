"""Arithmetic audit of the Robust Judges abstract (arXiv:2612.48457).

Only numbers printed in the abstract are used.  Exact quantities use
fractions.Fraction; normal quantiles use statistics.NormalDist.
"""
from fractions import Fraction
from math import sqrt
from statistics import NormalDist

ITEMS = 1940
JUDGMENTS = 68868
VLMS = 2
PROPERTIES = 6
RECALL_COMBINED = Fraction(741, 1000)
RECALL_SINGLE = Fraction(757, 1000)
P_COMBINED = 0.006
COST_FOLD = Fraction(23, 10)
STEREO_PRECISION = Fraction(1, 1)
STEREO_RECALL = Fraction(23, 100)
WEAPONS_TP_SHARE = Fraction(94, 100)


def judgments_per_item():
    return Fraction(JUDGMENTS, ITEMS)


def grid_cells():
    """Judgments per cell under naive full-factorial readings."""
    return {
        "per_vlm": Fraction(JUDGMENTS, VLMS),
        "per_item_vlm": Fraction(JUDGMENTS, ITEMS * VLMS),
        "per_item_property": Fraction(JUDGMENTS, ITEMS * PROPERTIES),
        "per_item_vlm_property": Fraction(JUDGMENTS, ITEMS * VLMS * PROPERTIES),
    }


def design_effect(rho, cluster_size=None):
    """DE = 1 + (m-1)*rho for judgments clustered inside one item."""
    m = float(judgments_per_item()) if cluster_size is None else cluster_size
    return 1.0 + (m - 1.0) * rho


def effective_n(rho):
    return JUDGMENTS / design_effect(rho)


def recall_gap():
    """Combined-prompt minus single-property recall, several readings."""
    gap = RECALL_COMBINED - RECALL_SINGLE
    miss_combined = 1 - RECALL_COMBINED
    miss_single = 1 - RECALL_SINGLE
    return {
        "gap": gap,
        "relative_recall": gap / RECALL_SINGLE,
        "miss_combined": miss_combined,
        "miss_single": miss_single,
        "relative_miss_increase": miss_combined / miss_single - 1,
        "extra_misses_per_1000_defects": -gap * 1000,
    }


def implied_se(p=P_COMBINED, gap=0.016, two_sided=True):
    """SE implied if p came from a normal test of the 0.016 gap."""
    nd = NormalDist()
    z = nd.inv_cdf(1 - p / 2) if two_sided else nd.inv_cdf(1 - p)
    return z, gap / z


def tost_margin_needed(p=P_COMBINED, gap=0.016, alpha=0.05):
    """Smallest equivalence margin a TOST at level alpha could pass.

    Uses the SE implied by the reported p (two-sided normal reading) and
    the (1-2*alpha) confidence interval TOST is equivalent to.
    """
    _, se = implied_se(p, gap, two_sided=True)
    z = NormalDist().inv_cdf(1 - alpha)
    return gap + z * se


def cluster_adjusted_z(rho, p=P_COMBINED):
    """What happens to the z behind p=0.006 if clustering was ignored."""
    z, _ = implied_se(p)
    return z / sqrt(design_effect(rho))


def cost_readings():
    combined = 1 / COST_FOLD
    return {
        "combined_cost_share": combined,
        "saving_share": 1 - combined,
        "naive_prompt_count_fold": Fraction(PROPERTIES, 1),
        "per_prompt_cost_vs_single": Fraction(PROPERTIES, 1) / COST_FOLD,
    }


def f1(precision, recall):
    precision, recall = Fraction(precision), Fraction(recall)
    return 2 * precision * recall / (precision + recall)


def max_f1(recall):
    """F1 ceiling at precision 1 for a given recall."""
    return f1(Fraction(1), recall)


def implied_precision(f1_value, recall):
    """Precision forced by an (F1, recall) pair; >1 means impossible."""
    f, r = Fraction(f1_value), Fraction(recall)
    return f * r / (2 * r - f)


def min_recall_for_f1(f1_value):
    """Recall needed for an F1 even at precision 1: R = F1/(2-F1)."""
    f = Fraction(f1_value)
    return f / (2 - f)


def wilson_lower_all_success(n, z=1.959964):
    """Wilson lower bound when all n flagged cases are correct."""
    return n / (n + z * z)


def zero_event_upper(n, alpha=0.05):
    """One-sided Clopper-Pearson upper bound after 0 events in n trials."""
    return 1 - alpha ** (1.0 / n)


def weapons_split(weapons_share_of_positives):
    """Recall inside/outside the weapons pairing, given 94% of TPs there.

    Overall stereotype recall is 0.23.  If the weapons pairing holds a
    share w of all stereotype positives, its recall is 0.94*0.23/w and
    the rest get 0.06*0.23/(1-w).  w below 0.94*0.23 is impossible.
    """
    w = Fraction(weapons_share_of_positives)
    tp_weapons = WEAPONS_TP_SHARE * STEREO_RECALL
    tp_rest = (1 - WEAPONS_TP_SHARE) * STEREO_RECALL
    return {
        "min_feasible_w": tp_weapons,
        "recall_weapons": tp_weapons / w,
        "recall_rest": tp_rest / (1 - w),
    }


def rotation_drop():
    """Recall at 15 degrees (78-95%) vs 90 degrees (26-37%)."""
    lo15, hi15 = Fraction(78, 100), Fraction(95, 100)
    lo90, hi90 = Fraction(26, 100), Fraction(37, 100)
    mid15, mid90 = (lo15 + hi15) / 2, (lo90 + hi90) / 2
    return {
        "min_drop": lo15 - hi90,
        "max_drop": hi15 - lo90,
        "mid15": mid15,
        "mid90": mid90,
        "mid_drop": mid15 - mid90,
        "mid_miss_ratio": (1 - mid90) / (1 - mid15),
    }


def fpr_counts_on_items():
    """Flag counts if an FPR percentage had denominator = 1,940 items."""
    return {pct: Fraction(pct, 1000) * ITEMS for pct in (15, 42, 99, 146, 231)}
