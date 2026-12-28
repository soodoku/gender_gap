"""Offline checks for the published snapshot. Run from the repository root."""

import runpy
import unittest
from pathlib import Path
from unittest.mock import patch


class SnapshotTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with patch("matplotlib.figure.Figure.savefig", autospec=True) as save:
            cls.plot = runpy.run_path("scripts/04_make_figures.py")
            cls.big_axis = save.call_args_list[3].args[0].axes[0]
        cls.readme = Path("readme.md").read_text()

    def test_history(self):
        p = self.plot
        self.assertEqual(p["n_consistent"], 23)
        self.assertEqual(p["n_above_list"], [8, 10, 11, 11, 13, 14, 15])
        self.assertEqual(len(p["all_points"]), 4104)
        for i in (0, -1):
            value = f"{p['n_above_list'][i]}/{p['n_consistent']}"
            self.assertIn(
                f"{value} ({p['pct_above'][i]:.0f}%) around {p['snapshot_years'][i]}",
                self.readme,
            )
        self.assertNotIn("outnumber", p["ax_bot"].get_title().lower())

    def test_distribution(self):
        p = self.plot
        self.assertEqual(
            sum(bar.get_height() for bar in p["ax_hist"].patches), len(p["data"])
        )
        self.assertEqual(sum(r["gpi"] > 1 for r in p["data"]), 152)
        self.assertEqual(len(p["data"]), 203)
        self.assertIn("152 of 203", self.readme)

    def test_region(self):
        p = self.plot
        first = p["regions_order"][-1]
        self.assertEqual(first, "North America")
        self.assertIn(f"{first} ({p['region_stats'][first]:.3f})", self.readme)

    def test_ranges(self):
        p = self.plot
        for axis, rows in [
            (p["ax_strip"], p["data"]),
            (self.big_axis, p["big"]),
            (p["ax"], p["lfpr_data"]),
        ]:
            lo, hi = axis.get_xlim()
            for row in rows:
                self.assertTrue(lo < row["gpi"] < hi, row["iso3"])

    def test_refresh(self):
        import csv
        import tempfile

        main = runpy.run_path("scripts/02_fetch_lfpr.py")["main"]
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "sample.csv"
            original = "iso3,gpi,female_lfpr,highlight\nJPN,1.2,60,yes\n"
            target.write_text(original)
            observations = []
            with patch.dict(
                main.__globals__,
                INPUT_FILE=target,
                fetch_indicator=lambda _: observations,
            ):
                with self.assertRaises(ValueError):
                    main()
                self.assertEqual(target.read_text(), original)
                observations.append(
                    {"countryiso3code": "JPN", "date": "2025", "value": 55.3}
                )
                main()
            with target.open() as f:
                row = next(csv.DictReader(f))
            self.assertEqual(row["lfpr_year"], "2025")
            self.assertEqual(row["gpi_year"], "2023")
            self.assertAlmostEqual(float(row["gpi"]), 0.98069, places=5)
            self.assertEqual(row["female_lfpr"], "55")
            self.assertEqual(row["highlight"], "yes")
