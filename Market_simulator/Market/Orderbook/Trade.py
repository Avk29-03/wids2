from dataclasses import dataclass
@dataclass(frozen=True)
class Trade:
    trade_id: int
    buy_order_id: int
    buyer_id: int
    sell_order_id: int
    seller_id: int
    price: float
    qty: int
    timestamp: float | None 