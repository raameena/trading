"""Offline tests for rolling-window report calculations."""
import unittest
import numpy as np
import pandas as pd
from rolling import generate_windows, aggregate, HORIZONS

class RollingWindowTests(unittest.TestCase):
    def setUp(self):
        self.cfg = {
            "initial_cash": 1100,
            "contribution": 250,
            "contribution_every_sessions": 10,
            "trading_fee_bps": 0,
            "dip_threshold": .10,
            "exit_drawdown": .15,
            "reentry_rebound": .05,
            "portfolios": {
                "Core": {"FZILX": 1/3, "VOO": 1/3, "QQQ": 1/3},
                "Tech1": {"FZILX":.25,"VOO":.25,"QQQ":.25,"MSFT":.125,"NVDA":.125},
                "Tech2": {"FZILX":.25,"VOO":.25,"QQQ":.25,"SOXX":.125,"TSM":.125},
                "Tech3": {"FZILX":.25,"VOO":.25,"QQQ":.25,"CRWD":.125,"ANET":.125},
            },
        }
        dates = pd.bdate_range("2024-01-02", periods=145)
        all_tickers = set().union(*[set(w) for w in self.cfg["portfolios"].values()])
        self.prices = pd.DataFrame({t:np.full(len(dates),100.0) for t in all_tickers},index=dates)

    def test_contribution_count_and_zero_profit_flat_prices(self):
        windows = generate_windows(self.prices,self.cfg,step=21)
        self.assertEqual(set(windows.horizon),set(HORIZONS))
        expected = {"2m":2100,"3m":2600,"5m":3600}
        for horizon,deposit in expected.items():
            subset=windows[windows.horizon==horizon]
            self.assertTrue((subset.contributed==deposit).all())
            self.assertTrue(np.allclose(subset.profit,0))
            self.assertTrue((subset.net_loss==False).all())
            self.assertEqual(len(subset.bot.unique()),12)
        summary=aggregate(windows)
        self.assertTrue(np.allclose(summary.loss_frequency,0))
        self.assertTrue(np.allclose(summary.frequency_profit_20,0))

    def test_latest_window_ends_at_last_date(self):
        windows=generate_windows(self.prices,self.cfg,step=21)
        for h in HORIZONS:
            self.assertEqual(windows[windows.horizon==h].end.max(),str(self.prices.index[-1].date()))

if __name__=="__main__":
    unittest.main()
