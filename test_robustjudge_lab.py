import unittest
from fractions import Fraction

import robustjudge_lab as lab


class TestClustering(unittest.TestCase):
    def test_judgments_per_item(self):
        self.assertEqual(lab.judgments_per_item(), Fraction(68868, 1940))
        self.assertAlmostEqual(float(lab.judgments_per_item()), 35.499, places=3)

    def test_grid_not_full_factorial(self):
        cells = lab.grid_cells()
        self.assertEqual(cells["per_vlm"], 34434)
        for key in ("per_item_vlm", "per_item_property", "per_item_vlm_property"):
            self.assertNotEqual(cells[key].denominator, 1, key)

    def test_design_effect(self):
        self.assertAlmostEqual(lab.design_effect(0.0), 1.0)
        self.assertAlmostEqual(lab.design_effect(0.1), 4.450, places=3)
        self.assertAlmostEqual(lab.effective_n(0.1), 15476, delta=2)

    def test_cluster_adjusted_z_shrinks(self):
        self.assertAlmostEqual(lab.cluster_adjusted_z(0.0), 2.748, places=3)
        self.assertAlmostEqual(lab.cluster_adjusted_z(0.05), 1.665, places=3)
        self.assertLess(lab.cluster_adjusted_z(0.2), 1.0)


class TestComparableRecall(unittest.TestCase):
    def test_gap_readings(self):
        g = lab.recall_gap()
        self.assertEqual(g["gap"], Fraction(-16, 1000))
        self.assertEqual(g["extra_misses_per_1000_defects"], 16)
        self.assertAlmostEqual(float(g["relative_miss_increase"]), 0.0658, places=4)

    def test_implied_se(self):
        z, se = lab.implied_se()
        self.assertAlmostEqual(z, 2.748, places=3)
        self.assertAlmostEqual(se, 0.005823, places=6)

    def test_tost_margin(self):
        margin = lab.tost_margin_needed()
        self.assertGreater(margin, 0.025)
        self.assertLess(margin, 0.026)
        self.assertGreater(margin, 0.02)  # a 2-point margin would fail

    def test_cost_readings(self):
        c = lab.cost_readings()
        self.assertEqual(c["combined_cost_share"], Fraction(10, 23))
        self.assertAlmostEqual(float(c["saving_share"]), 0.5652, places=4)
        self.assertEqual(c["per_prompt_cost_vs_single"], Fraction(60, 23))


class TestStereotype(unittest.TestCase):
    def test_f1_matches_low_end(self):
        self.assertEqual(lab.f1(1, Fraction(23, 100)), Fraction(46, 123))
        self.assertAlmostEqual(float(lab.f1(1, Fraction(23, 100))), 0.3740, places=4)

    def test_f1_high_end_needs_more_recall(self):
        need = lab.min_recall_for_f1(Fraction(38, 100))
        self.assertAlmostEqual(float(need), 0.23457, places=5)
        self.assertGreater(need, Fraction(23, 100))

    def test_precision_one_lower_bound_needs_count(self):
        self.assertAlmostEqual(lab.wilson_lower_all_success(10), 0.722, places=3)
        self.assertAlmostEqual(lab.wilson_lower_all_success(100), 0.963, places=3)

    def test_weapons_split(self):
        s = lab.weapons_split(Fraction(1, 4))
        self.assertEqual(s["min_feasible_w"], Fraction(2162, 10000))
        self.assertAlmostEqual(float(s["recall_weapons"]), 0.8648, places=4)
        self.assertAlmostEqual(float(s["recall_rest"]), 0.0184, places=4)
        ratio = s["recall_weapons"] / s["recall_rest"]
        self.assertEqual(ratio, 47)

    def test_weapons_share_half(self):
        s = lab.weapons_split(Fraction(1, 2))
        self.assertAlmostEqual(float(s["recall_weapons"]), 0.4324, places=4)
        self.assertAlmostEqual(float(s["recall_rest"]), 0.0276, places=4)


class TestRanges(unittest.TestCase):
    def test_rotation_drop_bounds(self):
        r = lab.rotation_drop()
        self.assertEqual(r["min_drop"], Fraction(41, 100))
        self.assertEqual(r["max_drop"], Fraction(69, 100))
        self.assertAlmostEqual(float(r["mid_miss_ratio"]), 5.074, places=3)

    def test_f1_ceiling_at_rotation_recall(self):
        ceiling = lab.max_f1(Fraction(51, 100))
        self.assertAlmostEqual(float(ceiling), 0.6755, places=4)
        self.assertGreater(
            lab.implied_precision(Fraction(68, 100), Fraction(51, 100)), 1
        )

    def test_blur_pair_implied_precision(self):
        p = lab.implied_precision(Fraction(94, 100), Fraction(90, 100))
        self.assertAlmostEqual(float(p), 0.9837, places=4)

    def test_zero_fpr_upper_depends_on_denominator(self):
        self.assertAlmostEqual(lab.zero_event_upper(1940), 0.001543, places=6)
        self.assertAlmostEqual(lab.zero_event_upper(3880), 0.000772, places=6)

    def test_fpr_counts(self):
        counts = lab.fpr_counts_on_items()
        self.assertEqual(counts[146], Fraction(28324, 100))
        self.assertEqual(counts[231], Fraction(44814, 100))


if __name__ == "__main__":
    unittest.main()
