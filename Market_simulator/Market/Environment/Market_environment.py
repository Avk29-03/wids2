from Orderbook.orderbook import OrderBook
from Orderbook.Bookside_heap import Bookside
from Event_sim.Events import EventType, Event
from Event_sim.Event_scheduler import EventScheduler
from Data.L1_snapshot import L1Snapshot
from Data.L2_snapshot import L2Snapshot
from Data.Tape import Tape
import Data.para as para
class MarketEnvironment:
    def __init__(self, day_length = 225000):
        self.params = para.DEFAULT_PARAMS.copy()
        self.day_length = day_length
        self.book = OrderBook()
        self.now = self.scheduler.now
        self.closed = False
        self.scheduler = EventScheduler(handler=self.handle_event)
        self.tape = Tape()
        self.l1_snapshots = ([])
        self.l2_snapshots = ([])
        self.scheduler.schedule_event(event_time=0.0,event_type=EventType.SNAPSHOT_L1)
        self.scheduler.schedule_event(event_time=0.0,event_type=EventType.SNAPSHOT_L2)

    def _extract_side(self, side: Bookside, depth: int):
        levels = []
        for price in side.iter_price():
            qty = side.limits[price].total_qty
            if qty>0:
                levels.append((price, qty))
            if len(levels) == depth:
                break
        return tuple(levels)
    def make_l1_snapshot(self) -> L1Snapshot:
        bid_price = self.book.buys.best_price()
        ask_price = self.book.sells.best_price()

        if bid_price is None:
            bid_qty = None
        else:
            bid_qty = self.book.buys.limits[bid_price].total_qty

        if ask_price is None:
            ask_qty = None
        else:
            ask_qty = self.book.sells.limits[ask_price].total_qty

        if bid_price is None or ask_price is None:
            spread = None
            mid = None
        else:
            spread = ask_price - bid_price
            mid = 0.5 * (ask_price + bid_price)

        return L1Snapshot(
            timestamp=self.scheduler.now,
            best_bid_price=bid_price,
            best_bid_qty=bid_qty,
            best_ask_price=ask_price,
            best_ask_qty=ask_qty,
            spread=spread,
            mid_price=mid
        )

    def make_l2_snapshot(self, depth:int) -> L2Snapshot:
        bids = self._extract_side(self.book.buys, depth)
        asks = self._extract_side(self.book.sells, depth)
        return L2Snapshot(timestamp = self.now, bidlevels = bids, asklevels = asks)


    def close(self): 
        self.now = 0
        self.closed = True

    def handle_event(self, event: Event):
        if event.type == EventType.ORDER_ARRIVAL:
            trade = self.book.add_order(event.payload)
            if trade is not None:
                self.tape.record_trade(trade)
        elif event.type == EventType.CANCEL:
            self.book.cancel(event.payload["order_id"])
        elif event.type == EventType.AGENT_ACTION:
            self.apply_action(event.payload)

        elif event.type == EventType.MARKET_CLOSE:
            self.close()
        elif event.type == EventType.L1_SNAPSHOT:
            self.l1_snapshots.append(self.make_l1_snapshot())
            self.scheduler.schedule_event(
                event_time=self.scheduler.now + self.params['L1_INTERVAL'],
                event_type=EventType.L1_SNAPSHOT
            )
        elif event.type == EventType.L2_SNAPSHOT:
            self.l2_snapshots.append(self.make_l2_snapshot(depth=10))
            self.scheduler.schedule_event(
            event_time=self.scheduler.now + self.params['L2_INTERVAL'],
            event_type=EventType.L2_SNAPSHOT
        )
    def step(self):
        import random
        self.now += self.params['TICK']

    def get_price(self):
        return self.price