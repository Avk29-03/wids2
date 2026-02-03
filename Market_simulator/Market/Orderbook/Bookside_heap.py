import heapq
from .Limit import Limit
class BookSide:
    def __init__(self, is_sell =True):
        self.limits = {}
        self.heap = []
        self.is_sell = is_sell
    def iter_prices(self):
        for price in sorted(self.limits.keys(), reverse=not self.is_sell):
            yield price
    def _to_heap(self, price):
        return price if self.is_sell else -price

    def _from_heap(self, heap_price):
        return heap_price if self.is_sell else -heap_price
    def get_or_create_limit(self, price):
        if price not in self.limits:
            self.limits[price] = Limit(price)
            heapq.heappush(self.heap, self._to_heap(price))
        return self.limits[price]
    def best_price(self):
        while self.heap:
            price = self._from_heap(self.heap[0])
            if price in self.limits and self.limits[price].total_qty > 0:
                return price
            else:
                heapq.heappop(self.heap)
        return None
    def remove_limit_if_empty(self, limit):
        if limit.total_qty == 0:
            del self.limits[limit.price]
    def best_limit(self):
        price = self.best_price()
        if price is None:
            return None
        else:
            return self.limits[price]