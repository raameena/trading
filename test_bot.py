import unittest
import pandas as pd
from bot import simulate
class PaperTests(unittest.TestCase):
    def setUp(self):
        self.cfg=dict(initial_cash=500,contribution=250,contribution_every_sessions=10,trading_fee_bps=0,dip_threshold=.1,exit_drawdown=.15,reentry_rebound=.05)
    def test_flat(self):
        p=pd.DataFrame({"X":[100.]*30},index=pd.bdate_range("2024-01-01",periods=30))
        for mode in "ABC":
            _,_,s=simulate(p,{"X":1.},mode,self.cfg)
            self.assertAlmostEqual(s["ending_value"],1000)
            self.assertAlmostEqual(s["profit"],0)
    def test_next_close_exit(self):
        p=pd.DataFrame({"X":[100.,80.,70.,75.,80.]},index=pd.bdate_range("2024-01-01",periods=5))
        _,trades,_=simulate(p,{"X":1.},"C",self.cfg)
        self.assertEqual(trades.iloc[1].side,"SELL")
        self.assertEqual(trades.iloc[1].date,p.index[2])
if __name__=="__main__":unittest.main()
