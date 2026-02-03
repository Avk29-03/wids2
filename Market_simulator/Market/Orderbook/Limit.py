from Order import Order
class Limit:
    def __init__(self,price):
        self.price = price
        self.head = None
        self.tail = None
        self.total_qty = 0
    def append(self, order: Order):
        order.limit = self

        if self.tail is None:
            self.head = self.tail = order
        else:
            order.prev = self.tail
            self.tail.next = order
            self.tail = order

        self.total_qty += order.qty
    def remove(self, order):
        if order.prev:
            order.prev.next = order.next
        else:
            self.head = order.next

        if order.next:
            order.next.prev = order.prev
        else:
            self.tail = order.prev

        self.total_qty -= order.qty

        order.prev = None
        order.next = None
        order.limit = None
    def pop_head(self):
        if self.head is None:
            return None

        order = self.head
        self.remove(order)
        return order
    def get_head_order(self):
        return self.head