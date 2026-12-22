"""Conservative observed metrics. Counter deltas only when explicitly validated."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class SalesSignal:
    units: int | None
    days: float | None
    reason: str


def interval_sales(previous: dict, current: dict, *, verified_counter: bool = False) -> SalesSignal:
    """Counter delta is an interval proxy, not settled orders or market sales."""
    if not verified_counter:
        return SalesSignal(None, None, "counter_semantics_not_verified")
    if previous.get("item_id") != current.get("item_id"):
        return SalesSignal(None, None, "different_listing")
    a, b = previous.get("sold_quantity"), current.get("sold_quantity")
    if type(a) is not int or type(b) is not int or a < 0 or b < 0:
        return SalesSignal(None, None, "unavailable_counter")
    try:
        t0 = datetime.fromisoformat(previous["collected_at"])
        t1 = datetime.fromisoformat(current["collected_at"])
        delta_days = (t1 - t0).total_seconds() / 86400
    except (KeyError, TypeError, ValueError):
        return SalesSignal(None, None, "invalid_timestamp")
    if delta_days <= 0:
        return SalesSignal(None, None, "invalid_interval")
    if b < a:
        return SalesSignal(None, delta_days, "counter_decreased_or_reset")
    return SalesSignal(b - a, delta_days, "observed_counter_delta_unverified_orders")
