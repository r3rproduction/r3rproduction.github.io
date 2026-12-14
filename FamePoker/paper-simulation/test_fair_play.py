import unittest

from fair_play import (
    append_hand_history, integrity_review, rake_quote, responsible_gaming_check,
    seed_commitment, verifiable_shuffle, verify_hand_history, verify_shuffle,
)

SEED = bytes(range(32))


class FairPlayTests(unittest.TestCase):
    def test_commit_reveal_shuffle_is_complete_and_reproducible(self):
        commitment = seed_commitment(SEED, "hand-1")
        deck = verifiable_shuffle(SEED, "hand-1", "public-entropy")
        self.assertEqual(52, len(deck))
        self.assertEqual(52, len(set(deck)))
        self.assertTrue(verify_shuffle(
            commitment=commitment, revealed_server_seed=SEED, hand_id="hand-1",
            client_entropy="public-entropy", claimed_deck=deck,
        ))
        changed = deck.copy(); changed[0], changed[1] = changed[1], changed[0]
        self.assertFalse(verify_shuffle(
            commitment=commitment, revealed_server_seed=SEED, hand_id="hand-1",
            client_entropy="public-entropy", claimed_deck=changed,
        ))

    def test_hand_history_detects_tampering(self):
        history = append_hand_history([], {"type": "deal", "hand_id": "h1"})
        history = append_hand_history(history, {"type": "action", "seat": 2, "action": "call"})
        self.assertTrue(verify_hand_history(history))
        history[1]["event"]["action"] = "fold"
        self.assertFalse(verify_hand_history(history))

    def test_rake_is_capped_transparent_and_no_flop_no_drop(self):
        self.assertEqual(0, rake_quote(10_000, 500, 300, flop_seen=False).rake_minor)
        quote = rake_quote(10_000, 500, 300, flop_seen=True)
        self.assertEqual((300, 9_700), (quote.rake_minor, quote.net_pot_minor))

    def test_integrity_score_requires_human_review_not_auto_ban(self):
        result = integrity_review({"multi_account_evidence": 1, "chip_dumping_pattern": 1})
        self.assertEqual("human_review", result["action"])
        self.assertFalse(result["automatic_ban"])

    def test_responsible_gaming_blocks_excluded_and_limits(self):
        result = responsible_gaming_check(
            age_verified=True, self_excluded=True, session_minutes=61,
            session_limit_minutes=120, net_loss_minor=0, loss_limit_minor=10_000,
            deposit_minor=0, deposit_limit_minor=10_000,
        )
        self.assertFalse(result["allowed_paper"])
        self.assertIn("self_excluded", result["reasons"])
        self.assertTrue(result["reality_check_required"])


if __name__ == "__main__":
    unittest.main()
