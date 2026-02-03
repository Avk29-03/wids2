from dataclasses import dataclass, field
from enum import Enum
from typing import Any

class EventType(Enum):
    ORDER_ARRIVAL = 1
    ORDER_CANCELLATION = 2
    MARKET_OPEN = 3
    MARKET_CLOSE = 4
    AGENT_ACTION = 5
    SNAPSHOT_L1 = 6
    SNAPSHOT_L2 = 7
@dataclass(order=True) #lets us compare by time and then seq
class Event:
    event_type: EventType = field(compare=False)
    time: float
    seq : int
    payload: Any = field(compare=False)

