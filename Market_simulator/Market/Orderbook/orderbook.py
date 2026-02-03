from .Bookside_heap import BookSide
from .Enum import OrderType
from .Order import Order
from .Trade import Trade
class OrderBook:
    def __init__(self):
        self.buys = BookSide(is_sell =False)
        self.sells = BookSide(is_sell =True)
        self.order_map = {}
        self.trade_id_counter = 0
    def _match_buy(self, order: Order) -> list[Trade]:
        trades = []
        while order.qty > 0:
            best_price = self.sells.best_price()
            if best_price is None:
                break
            is_market = (order.order_type == OrderType.MARKET)

            if not is_market and best_price > order.price:
                break
            limit = self.sells.limits[best_price]
            resting = limit.head
            if resting is None:
    
                self.sells.remove_limit_if_empty(limit)
                continue
            trade_qty = min(order.qty, resting.qty)
            trade = Trade(
                trade_id = self.trade_id_counter,
                buy_order_id = order.id,
                buyer_id = order.agent_id,
                sell_order_id = resting.id,
                seller_id = resting.agent_id,
                price = best_price,
                qty = trade_qty,
                timestamp = None
            )
            trades.append(trade)
            self.trade_id_counter += 1
            order.qty -= trade_qty
            resting.qty -= trade_qty
            limit.total_qty -= trade_qty
            if resting.qty == 0:
                limit.remove(resting)
                del self.order_map[resting.id]
                self.sells.remove_limit_if_empty(limit)
        return trades
    def _match_sell(self, order: Order)-> list[Trade]:
        trades = []
        while order.qty > 0:
            best_price = self.buys.best_price()
            if best_price is None:
                break
            is_market = (order.order_type == OrderType.MARKET)

            if not is_market and best_price < order.price:
                break
            limit = self.buys.limits[best_price]
            resting = limit.head
            if resting is None:
                self.buys.remove_limit_if_empty(limit)
                continue

            trade_qty = min(order.qty, resting.qty)
            trade = Trade(
                trade_id = self.trade_id_counter,
                buy_order_id = resting.id,
                buyer_id = resting.agent_id,
                sell_order_id = order.id,
                seller_id = order.agent_id,
                price = best_price,
                qty = trade_qty,
                timestamp = None
            )
            trades.append(trade)
            self.trade_id_counter += 1
            order.qty -= trade_qty
            resting.qty -= trade_qty
            limit.total_qty -= trade_qty
            if resting.qty == 0:
                limit.remove(resting)
                del self.order_map[resting.id]
                self.buys.remove_limit_if_empty(limit)
        return trades
    def add_order(self, order: Order) -> list[Trade]:
        if order.side == "B":
            trade =self._match_buy(order)
        else:
            trade = self._match_sell(order)
        if order.order_type == OrderType.LIMIT and order.qty > 0:
            self._add_to_book(order)

        if order.order_type == OrderType.MARKET:
             order.qty = 0   # explicitly consume / cancel remainder
        return trade
    def _add_to_book(self, order: Order):
        side = self.buys if order.side == "B" else self.sells
        limit = side.get_or_create_limit(order.price)
        limit.append(order)
        self.order_map[order.id] = order
    def cancel(self, order_id):
        order = self.order_map.get(order_id)
        if not order:
            return

        limit = order.limit
        limit.remove(order)

        side = self.buys if order.side == "B" else self.sells
        side.remove_limit_if_empty(limit)

        del self.order_map[order_id]       
    def reset(self):
        self.buys = BookSide(is_sell =False)
        self.sells = BookSide(is_sell =True)
        self.order_map = {}
        self.trade_id_counter = 0