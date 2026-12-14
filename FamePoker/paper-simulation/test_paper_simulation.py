import unittest
from paper_simulation import FeeConfig, Player, paper_deposit, paper_withdrawal

class PaperSimulationTests(unittest.TestCase):
    def setUp(self):
        self.cfg = FeeConfig()
        self.player = Player(age=30, jurisdiction="QC", kyc_verified=True,
                             weekly_deposit_limit_cents=50000)

    def test_quebec_not_authorized_by_default(self):
        with self.assertRaises(PermissionError):
            paper_deposit(self.player, 10000, self.cfg, set())

    def test_paper_deposit_fee_added_transparently(self):
        q = paper_deposit(self.player, 10000, self.cfg, {"QC"})
        self.assertEqual(q["fee_cents"], 250)
        self.assertEqual(q["total_charged_cents"], 10250)
        self.assertFalse(q["real_money"])

    def test_weekly_limit(self):
        with self.assertRaises(PermissionError):
            paper_deposit(self.player, 50001, self.cfg, {"QC"})

    def test_underage_and_self_excluded_blocked(self):
        young = Player(age=17, jurisdiction="QC", kyc_verified=True, weekly_deposit_limit_cents=10000)
        excluded = Player(age=30, jurisdiction="QC", kyc_verified=True, self_excluded=True,
                          weekly_deposit_limit_cents=10000)
        for p in (young, excluded):
            with self.assertRaises(PermissionError):
                paper_deposit(p, 1000, self.cfg, {"QC"})

    def test_paper_withdrawal_fee_and_same_identity(self):
        paper_deposit(self.player, 10000, self.cfg, {"QC"})
        q = paper_withdrawal(self.player, 10000, self.cfg, {"QC"})
        self.assertEqual(q["fee_cents"], 250)
        self.assertEqual(q["net_received_cents"], 9750)
        paper_deposit(self.player, 10000, self.cfg, {"QC"})
        with self.assertRaises(PermissionError):
            paper_withdrawal(self.player, 1000, self.cfg, {"QC"}, same_identity=False)

    def test_aml_threshold_flag(self):
        rich = Player(age=30, jurisdiction="QC", kyc_verified=True,
                      weekly_deposit_limit_cents=2000000)
        q = paper_deposit(rich, 1000000, self.cfg, {"QC"})
        self.assertTrue(q["aml_review_required"])

if __name__ == "__main__":
    unittest.main()
