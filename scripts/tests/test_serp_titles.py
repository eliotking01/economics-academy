"""serp_titles.py - the titles of the generated bank and practice topic pages.

The width table is the part a later "tidy" could quietly break, so it is
pinned against Chrome's own figures: each REFERENCE value is what
`canvas.measureText` returned for that exact string in 20px Arial (Chrome
158, macOS, 2026-11-28). Summing advances ignores kerning, so the table may
read a little wide and never narrow - which is the safe direction for a
"does it fit" test.

    python3 -m unittest discover scripts/tests
"""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import serp_titles as st  # noqa: E402

REFERENCE = {
    "Arguments For & Against Regulation Past Paper Questions – Edexcel B": 637.001953125,
    "Balance of Payments (Theme 2) Past Paper Questions – Edexcel": 580.29296875,
    "Competitive Wage Determination Past Paper Questions – AQA": 557.294921875,
    "Wage Determination: Monopsony Past Paper Questions – AQA": 560.654296875,
    "Elasticities of Demand Past Paper Questions – Edexcel A-Level": 564.7265625,
    "Profit Practice Questions – AQA A-Level Economics": 461.298828125,
}
KERNING_SLACK_PX = 3.0


class WidthTableTests(unittest.TestCase):
    def test_matches_chrome_within_kerning(self):
        for text, chrome in REFERENCE.items():
            got = st.width_px(text)
            self.assertGreaterEqual(got, chrome - 1e-9, text)
            self.assertLessEqual(got, chrome + KERNING_SLACK_PX, text)

    def test_every_advance_is_a_whole_font_unit_and_listed_once(self):
        seen = [c for chars in st._ADVANCES.values() for c in chars]
        self.assertEqual(len(seen), len(set(seen)))
        for c in map(chr, range(32, 127)):
            self.assertIn(c, st.ADVANCE, f"printable ASCII {c!r} missing")

    def test_unknown_character_raises(self):
        with self.assertRaises(ValueError):
            st.width_px("Café ☕")


class LadderTests(unittest.TestCase):
    def test_the_brand_rung_is_tried_first_and_drops_out_when_long(self):
        # Measured 2026-11-28: with either kind, the brand rung is over
        # 600px even for a three-letter topic, so it is tried and dropped.
        self.assertTrue(st.candidates("Tax", st.PRACTICE, "AQA")[0]
                        .endswith("| Economics Academy"))
        self.assertEqual(st.title("Profit", st.PRACTICE, "AQA"),
                         "Profit Practice Questions – AQA A-Level Economics")

    def test_first_fitting_rung_wins(self):
        for topic in ("Profit", "Elasticities of Demand",
                      "Wage Determination: Monopsony"):
            got = st.title(topic, st.PAST_PAPER, "AQA")
            rungs = st.candidates(topic, st.PAST_PAPER, "AQA")
            first_fit = next(r for r in rungs if st.width_px(r) <= st.BUDGET_PX)
            self.assertEqual(got, first_fit)

    def test_nothing_fits_falls_back_to_the_last_rung(self):
        topic = "A Topic Name Long Enough That No Rung Of The Ladder Can Fit"
        got = st.title(topic, st.PAST_PAPER, "Edexcel B")
        self.assertEqual(got, f"{topic} Past Paper Questions – Edexcel B")
        self.assertGreater(st.width_px(got), st.BUDGET_PX)

    def test_proposal_examples(self):
        # Three rows of seo/24's before/after table, end to end from the
        # notes data.
        self.assertEqual(
            st.for_notes_page(
                "aqa-a2-micro",
                "1-6-4-wage-determination-imperfectly-competitive-labour-markets",
                st.PAST_PAPER),
            "Wage Determination: Monopsony Past Paper Questions – AQA")
        self.assertEqual(
            st.for_notes_page("edexcel-theme-1",
                              "1-2-3-price-income-cross-elasticities-of-demand",
                              st.PAST_PAPER),
            "Elasticities of Demand Past Paper Questions – Edexcel A-Level")
        self.assertEqual(
            st.for_notes_page("edexcel-b-theme-3", "3-4-3-controlling-mncs",
                              st.PRACTICE),
            "Controlling MNCs Practice Questions – Edexcel B A-Level")


class BoardLabelTests(unittest.TestCase):
    def test_labels_come_from_boards_json(self):
        self.assertEqual(st.board_label("edexcel-theme-2"), "Edexcel")
        self.assertEqual(st.board_label("edexcel-b-theme-4"), "Edexcel B")
        self.assertEqual(st.board_label("aqa-a2-macro"), "AQA")
        with self.assertRaises(KeyError):
            st.board_label("ocr")


if __name__ == "__main__":
    unittest.main()
