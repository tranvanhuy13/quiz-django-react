"""Passing baseline cases; fractional scores and the exact pass boundary are absent."""

import unittest

from quiz.result_summary import passed_quiz, score_percentage


class ResultSummaryBaselineTests(unittest.TestCase):
    def test_all_correct(self):
        self.assertEqual(score_percentage(10, 10), 100.0)
        self.assertTrue(passed_quiz(10, 10))

    def test_all_wrong(self):
        self.assertEqual(score_percentage(0, 10), 0.0)
        self.assertFalse(passed_quiz(0, 10))

    def test_empty_quiz(self):
        self.assertEqual(score_percentage(0, 0), 0.0)
        self.assertFalse(passed_quiz(0, 0))


if __name__ == "__main__":
    unittest.main()
