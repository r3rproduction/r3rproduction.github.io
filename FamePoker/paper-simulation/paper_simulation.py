"""Fame Poker PAPER simulation only. No PayPal, no real money, no network."""
from dataclasses import dataclass

@dataclass
class Player:
    age: int
    jurisdiction: str
    kyc_verified: bool
    self_excluded: bool = False
    weekly_deposit_limit_cents: int = 0
    deposited_this_week_cents: int = 0
    balance_cents: int = 0

@dataclass
class FeeConfig:
    # Example simulation rates only; real rates are not approved.
    deposit_bps: int = 250
    withdrawal_bps: int = 250
    fixed_cents: int = 0

def fee(amount_cents: int, bps: int, fixed_cents: int) -> int:
    if amount_cents <= 0:
        raise ValueError("amount_must_be_positive")
    return (amount_cents * bps + 9999) // 10000 + fixed_cents

def quote_deposit(amount_cents: int, cfg: FeeConfig) -> dict:
    f = fee(amount_cents, cfg.deposit_bps, cfg.fixed_cents)
    return {"mode": "PAPER", "gross_credit_cents": amount_cents, "fee_cents": f,
            "total_charged_cents": amount_cents + f, "real_money": False}

def quote_withdrawal(amount_cents: int, cfg: FeeConfig) -> dict:
    f = fee(amount_cents, cfg.withdrawal_bps, cfg.fixed_cents)
    if f >= amount_cents:
        raise ValueError("fee_must_be_less_than_withdrawal")
    return {"mode": "PAPER", "requested_cents": amount_cents, "fee_cents": f,
            "net_received_cents": amount_cents - f, "real_money": False}

def eligibility(player: Player, authorized_jurisdictions: set[str]) -> tuple[bool, str]:
    if player.self_excluded:
        return False, "self_excluded"
    if player.jurisdiction not in authorized_jurisdictions:
        return False, "jurisdiction_not_authorized"
    minimum_age = 18 if player.jurisdiction in {"QC", "AB", "MB"} else 19
    if player.age < minimum_age:
        return False, "underage"
    if not player.kyc_verified:
        return False, "kyc_required"
    if player.weekly_deposit_limit_cents <= 0:
        return False, "deposit_limit_required"
    return True, "paper_eligible"

def paper_deposit(player: Player, amount_cents: int, cfg: FeeConfig,
                  authorized_jurisdictions: set[str]) -> dict:
    ok, reason = eligibility(player, authorized_jurisdictions)
    if not ok:
        raise PermissionError(reason)
    if player.deposited_this_week_cents + amount_cents > player.weekly_deposit_limit_cents:
        raise PermissionError("weekly_deposit_limit_exceeded")
    q = quote_deposit(amount_cents, cfg)
    player.deposited_this_week_cents += amount_cents
    player.balance_cents += amount_cents
    q["aml_review_required"] = amount_cents >= 1_000_000  # 10,000 CAD in cents
    return q

def paper_withdrawal(player: Player, amount_cents: int, cfg: FeeConfig,
                     authorized_jurisdictions: set[str], same_identity: bool = True) -> dict:
    ok, reason = eligibility(player, authorized_jurisdictions)
    if not ok:
        raise PermissionError(reason)
    if not same_identity:
        raise PermissionError("same_identity_required")
    if amount_cents > player.balance_cents:
        raise PermissionError("insufficient_paper_balance")
    q = quote_withdrawal(amount_cents, cfg)
    player.balance_cents -= amount_cents
    q["aml_review_required"] = amount_cents >= 1_000_000
    return q
