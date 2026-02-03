from dataclasses import dataclass
@dataclass(frozen=True)
class L1Snapshot:
    timestamp: float
    best_bid_price: float
    best_bid_qty: float
    best_ask_price: float
    best_ask_qty: float
    spread: float
    mid_price: float