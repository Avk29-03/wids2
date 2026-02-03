from enum import Enum

class OrderType(Enum):
    LIMIT = 1
    MARKET = 2
class ActionType(Enum):
    PLACE_LIMIT = 1
    PLACE_MARKET = 2
    CANCEL = 3
    MODIFY = 4