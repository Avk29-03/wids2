from dataclasses import dataclass
@dataclass(frozen=True)
class PlaceLimitOrder:
    side: str
    price: float
    qty: int
    pass
class PlaceMarketOrder:
    side : str
    qty : int
    pass
class CancelOrder:
    order_id : str
    pass
