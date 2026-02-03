import random
from Agents.base_agent import Agent
from Agents.Action_space import PlaceLimit, PlaceMarket
class RandomAgent(Agent):
    def get_action(self, market_view):
        l1 = market_view.l1
        if l1.best_bid is None or l1.best_ask is None:
            return None

        side = random.choice(["B", "S"])
        qty = random.randint(1, 5)

        if random.random() < 0.5:
            return PlaceMarket(side=side, qty=qty)

        mid = l1.mid_price
        offset = random.choice([-1, 1]) * random.random()
        price = mid + offset

        return PlaceLimit(side=side, price=price, qty=qty)
