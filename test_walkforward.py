import unittest

import pandas as pd

from walkforward import folds, win

DAYS = pd.Index(pd.bdate_range("2024-01-02", periods=20))
FRAME = pd.DataFrame({"date": DAYS.repeat(3)})


class WalkForwardTest(unittest.TestCase):
    def test_folds_step_by_test_size(self):
        self.assertEqual(list(folds(20, 8, 5)), [8, 13, 18])
        self.assertEqual(list(folds(8, 8, 5)), [])

    def test_train_ends_before_test(self):
        for s in folds(len(DAYS), 8, 5):
            train = win(FRAME, DAYS, s - 8, s - 1)
            test = win(FRAME, DAYS, s, s + 5)
            self.assertLess(train["date"].max(), test["date"].min())

    def test_test_windows_cover_out_of_sample_once(self):
        tests = pd.concat([win(FRAME, DAYS, s, s + 5) for s in folds(len(DAYS), 8, 5)])
        pd.testing.assert_frame_equal(tests, FRAME[FRAME["date"] >= DAYS[8]])


if __name__ == "__main__":
    unittest.main()
