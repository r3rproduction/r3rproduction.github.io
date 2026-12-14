"""Fame Poker fair-play primitives — PAPER ONLY.

This module proves design intent in simulation. It is not a certified RNG,
not a gambling platform, and must never be used for real-money play without
independent laboratory certification, licensing, and written approvals.
"""
from __future__ import annotations

import hashlib
import hmac
import json
from dataclasses import dataclass
from typing import Any, Iterable, Mapping, Sequence

RANKS = "23456789TJQKA"
SUITS = "cdhs"
DECK = tuple(f"{rank}{suit}" for suit in SUITS for rank in RANKS)
DOMAIN = b"fame-poker-paper-fair-play-v1\0"


def _canonical(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()


def seed_commitment(server_seed: bytes, hand_id: str) -> str:
    """Commit to a secret server seed before cards are dealt."""
    if len(server_seed) < 32:
        raise ValueError("server_seed must contain at least 32 bytes")
    if not hand_id.strip():
        raise ValueError("hand_id is required")
    return hashlib.sha256(DOMAIN + hand_id.encode() + b"\0" + server_seed).hexdigest()


class _HmacStream:
    def __init__(self, key: bytes, context: bytes):
        self.key = key
        self.context = context
        self.counter = 0
        self.buffer = b""

    def _fill(self) -> None:
        self.buffer += hmac.new(
            self.key,
            DOMAIN + self.context + self.counter.to_bytes(8, "big"),
            hashlib.sha256,
        ).digest()
        self.counter += 1

    def randbelow(self, upper: int) -> int:
        """Unbiased integer in [0, upper) using rejection sampling."""
        if upper <= 0:
            raise ValueError("upper must be positive")
        if upper == 1:
            return 0
        bits = (upper - 1).bit_length()
        byte_count = (bits + 7) // 8
        limit = (1 << bits) - ((1 << bits) % upper)
        while True:
            while len(self.buffer) < byte_count:
                self._fill()
            raw, self.buffer = self.buffer[:byte_count], self.buffer[byte_count:]
            value = int.from_bytes(raw, "big") & ((1 << bits) - 1)
            if value < limit:
                return value % upper


def verifiable_shuffle(server_seed: bytes, hand_id: str, client_entropy: str = "") -> list[str]:
    """Return a full 52-card deck reproducible after the seed is revealed.

    Production design requirement: publish seed_commitment before dealing,
    accept optional public/client entropy fixed before dealing, reveal the
    server seed only after the hand, then let anyone recompute this deck.
    """
    if len(server_seed) < 32:
        raise ValueError("server_seed must contain at least 32 bytes")
    context = hand_id.encode() + b"\0" + client_entropy.encode()
    stream = _HmacStream(server_seed, context)
    deck = list(DECK)
    for index in range(len(deck) - 1, 0, -1):
        swap = stream.randbelow(index + 1)
        deck[index], deck[swap] = deck[swap], deck[index]
    return deck


def verify_shuffle(
    *, commitment: str, revealed_server_seed: bytes, hand_id: str,
    client_entropy: str, claimed_deck: Sequence[str]
) -> bool:
    return (
        hmac.compare_digest(commitment, seed_commitment(revealed_server_seed, hand_id))
        and list(claimed_deck) == verifiable_shuffle(revealed_server_seed, hand_id, client_entropy)
        and len(set(claimed_deck)) == 52
    )


def append_hand_history(history: Sequence[Mapping[str, Any]], event: Mapping[str, Any]) -> list[dict[str, Any]]:
    """Append an event to a tamper-evident hash chain."""
    previous = history[-1]["event_hash"] if history else "GENESIS"
    record = {"sequence": len(history), "previous_hash": previous, "event": dict(event)}
    record["event_hash"] = hashlib.sha256(DOMAIN + _canonical(record)).hexdigest()
    return [*history, record]


def verify_hand_history(history: Sequence[Mapping[str, Any]]) -> bool:
    previous = "GENESIS"
    for sequence, record in enumerate(history):
        if record.get("sequence") != sequence or record.get("previous_hash") != previous:
            return False
        unsigned = {key: record[key] for key in ("sequence", "previous_hash", "event")}
        expected = hashlib.sha256(DOMAIN + _canonical(unsigned)).hexdigest()
        if not hmac.compare_digest(str(record.get("event_hash", "")), expected):
            return False
        previous = expected
    return True


@dataclass(frozen=True)
class RakeQuote:
    pot_minor: int
    rake_minor: int
    net_pot_minor: int
    rake_bps: int
    cap_minor: int
    flop_seen: bool
    no_flop_no_drop: bool = True


def rake_quote(pot_minor: int, rake_bps: int, cap_minor: int, flop_seen: bool) -> RakeQuote:
    """Transparent rake quote in integer minor units; no floating-point money."""
    if pot_minor < 0 or cap_minor < 0 or not 0 <= rake_bps <= 10_000:
        raise ValueError("invalid rake inputs")
    rake = 0 if not flop_seen else min(cap_minor, (pot_minor * rake_bps) // 10_000)
    return RakeQuote(pot_minor, rake, pot_minor - rake, rake_bps, cap_minor, flop_seen)


def integrity_review(signals: Mapping[str, float]) -> dict[str, Any]:
    """Score review signals; never auto-convict a player from a score alone."""
    weights = {
        "shared_device_or_payment": 30,
        "coordinated_timing": 20,
        "chip_dumping_pattern": 30,
        "bot_like_action_timing": 15,
        "impossible_travel": 15,
        "multi_account_evidence": 35,
    }
    unknown = set(signals) - set(weights)
    if unknown:
        raise ValueError(f"unknown signals: {sorted(unknown)}")
    score = 0.0
    for name, strength in signals.items():
        if not 0 <= strength <= 1:
            raise ValueError("signal strength must be between 0 and 1")
        score += weights[name] * strength
    score = min(100.0, score)
    action = "monitor" if score < 35 else "human_review" if score < 70 else "restrict_pending_human_review"
    return {"score": round(score, 2), "action": action, "automatic_ban": False}


def responsible_gaming_check(
    *, age_verified: bool, self_excluded: bool, session_minutes: int,
    session_limit_minutes: int, net_loss_minor: int, loss_limit_minor: int,
    deposit_minor: int, deposit_limit_minor: int,
) -> dict[str, Any]:
    reasons: list[str] = []
    if not age_verified:
        reasons.append("age_not_verified")
    if self_excluded:
        reasons.append("self_excluded")
    if session_minutes >= session_limit_minutes:
        reasons.append("session_limit_reached")
    if net_loss_minor >= loss_limit_minor:
        reasons.append("loss_limit_reached")
    if deposit_minor > deposit_limit_minor:
        reasons.append("deposit_limit_exceeded")
    return {"allowed_paper": not reasons, "reasons": reasons, "reality_check_required": session_minutes >= 60}
