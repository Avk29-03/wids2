from dataclasses import dataclass
from enum import Enum
from typing import Any

class EventType(Enum):
    ORDER_ARRIVAL = 1
    ORDER_CANCELLATION = 2
    MARKET_OPEN = 3
    MARKET_CLOSE = 4
    AGENT_ACTION = 5
    L1_SNAPSHOT = 6
    L2_SNAPSHOT = 7
@dataclass(order=True) #lets us compare by time and then seq
class Event:
    event_type: EventType
    time: float
    seq : int
    payload: Any = None