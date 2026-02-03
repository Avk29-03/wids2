from dataclasses import dataclass
from Market.Environment.Market_environment import L1Snapshot, L2Snapshot
@dataclass(frozen=True)
class MarketView:
    l1: L1Snapshot
    l2: L2Snapshot | None = None
