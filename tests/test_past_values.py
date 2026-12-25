from unittest import TestCase

import pandas.testing as pdt
from pandas import Series

from .context import pandas_ta


class TestPastValues(TestCase):
    """Changing the last candle must not change earlier values."""

    def setUp(self):
        close = [10, 12, 11, 13, 12, 14, 13, 15, 14, 16] * 3
        self.close = Series(close, dtype=float)
        self.high = self.close + 1
        self.low = self.close - 1

    def test_psar(self):
        for last in (0.5, 100.0):
            high, low = self.high.copy(), self.low.copy()
            high.iloc[-1], low.iloc[-1] = last + 1, last - 1
            before = pandas_ta.psar(self.high, self.low).iloc[:-1]
            after = pandas_ta.psar(high, low).iloc[:-1]
            pdt.assert_frame_equal(before, after)

    def test_ssf(self):
        close = self.close.copy()
        close.iloc[-1] = 100.0
        for poles in (2, 3):
            before = pandas_ta.ssf(self.close, poles=poles).iloc[:-1]
            after = pandas_ta.ssf(close, poles=poles).iloc[:-1]
            pdt.assert_series_equal(before, after)
