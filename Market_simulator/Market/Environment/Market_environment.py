from dataclasses import asdict
from Market.Orderbook.orderbook import OrderBook
from Market.Orderbook.Bookside_heap import BookSide
from Market.Event_sim.Events import EventType, Event
from Market.Event_sim.Event_scheduler import EventScheduler
from Data.L1_snapshot import L1Snapshot
from Data.L2_snapshot import L2Snapshot
from Data.Tape import Tape
import Data.para as para
from Agents.base_agent import Agent
from Agents.Obs_space import MarketView
class MarketEnvironment:
    def __init__(self, day_length = 225000):
        self.params = para.DEFAULT_PARAMS.copy()
        self.day_length = day_length
        self.book = OrderBook()
        self.closed = False
        self.scheduler = EventScheduler(handler=self.handle_event)
        self.now = self.scheduler.now
        self.tape = Tape()
        self.l1_snapshots = ([])
        self.l2_snapshots = ([])
        self.next_l1_time = 0
        self.next_l2_time = 0
        self.MarketView = MarketView(l1=None, l2=None)
        self.agents: list[Agent] = []

        #self.scheduler.schedule_event(event_time=0.0,event_type=EventType.SNAPSHOT_L1)
        #self.scheduler.schedule_event(event_time=0.0,event_type=EventType.SNAPSHOT_L2)
        self.scheduler.schedule_event(event_time= self.day_length,event_type=EventType.MARKET_CLOSE)

    def add_agent(self, agent: Agent):
        self.agents.append(agent)
    def _extract_side(self, side: BookSide, depth: int):
        levels = []
        for price in side.iter_prices():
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

    def maybe_snapshot(self):
        now = self.scheduler.now

        while now >= self.next_l1_time:
            self.l1_snapshots.append(self.make_l1_snapshot())
            self.next_l1_time += self.params['L1_INTERVAL']

        while now >= self.next_l2_time:
            self.l2_snapshots.append(self.make_l2_snapshot(depth=10))
            self.next_l2_time += self.params['L2_INTERVAL']
    def close(self): 
        self.now = 0
        self.closed = True

    def handle_event(self, event: Event):
        if event.event_type == EventType.ORDER_ARRIVAL:
            trades = self.book.add_order(event.payload)
            if trades is not None:
                for t in trades:
                    trade = t._replace(timestamp=self.scheduler.now)
                    self.tape.record_trade(trade)
        elif event.event_type == EventType.ORDER_CANCELLATION:
            self.book.cancel(event.payload["order_id"])
        elif event.event_type == EventType.AGENT_ACTION:
            self.apply_action(event.payload)

        elif event.event_type == EventType.MARKET_CLOSE:
            self.close()
        if self.closed:
            return
        self.maybe_snapshot()
        for agent in self.agents:
            action = agent.get_action(market_view)
            if action:
                self.process_action(agent, action)

        '''elif event.event_type == EventType.SNAPSHOT_L1:
            if self.closed:
                return
            self.l1_snapshots.append(self.make_l1_snapshot())
            self.scheduler.schedule_event(
                event_time=self.scheduler.now + self.params['L1_INTERVAL'],
                event_type=EventType.SNAPSHOT_L1
            )'''
        '''elif event.event_type == EventType.SNAPSHOT_L2:
            if self.closed:
                return
            self.l2_snapshots.append(self.make_l2_snapshot(depth=10))
            self.scheduler.schedule_event(
            event_time=self.scheduler.now + self.params['L2_INTERVAL'],
            event_type=EventType.SNAPSHOT_L2'''
        
    def step(self):
        import random
        self.now += self.params['TICK']

    def get_price(self):
        return self.price