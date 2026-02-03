from dataclasses import dataclass
from .Limit import Limit
@dataclass
class Order:
    id: int
    price: float
    side: str  # 'B' for buy, 'S' for sell
    qty: int
    timestamp: float
    order_type: int # 2 for limit, 1 for market
    next: 'Order' = None
    prev: 'Order' = None
    limit: 'Limit' = None
    agent_id: int = None

