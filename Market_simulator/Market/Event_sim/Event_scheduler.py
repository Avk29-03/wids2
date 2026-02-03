import heapq
from Events import EventType, Event
from Environment.Market_environment import MarketEnvironment
class EventScheduler():
    def __init__(self, handler ):
        self.now = 0
        self._queue = []
        self._seq = 0
        self.handler = handler
    
    def schedule_event(self, event_time: float, event_type: EventType, payload = None):
        self._seq += 1
        event = Event(event_type=event_type, time=event_time, seq=self._seq, payload=payload)
        heapq.heappush(self._queue, event)
    
    def next_event(self):
        if  not self._queue:
            return None            
        else:
            return heapq.heappop(self._queue)
    def run(self, until=None):
        while self._queue:
            event = self.next_event()
            if event.type == EventType.MARKET_CLOSE:
                self.handler(event)
                break
            if until is not None and event.time > until:
                 break
            assert event.time >= self.now, "Event time moved backwards"


            self.now = event.time
            self.handler(event)
