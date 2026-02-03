from base_agent import Agent
class NoiseTrader(Agent):
    def __init__(self, agent_id, name, trade_probability=0.5):
        super().__init__(agent_id, name)
        self.trade_probability = trade_probability

    def act(self, observation):
        import random
        if random.random() < self.trade_probability:
            action = random.choice(['buy', 'sell', 'hold'])
            quantity = random.randint(1, 10)
            return {'action': action, 'quantity': quantity}
        else:
            return {'action': 'hold', 'quantity': 0}
    def reset(self):
        super().reset()
class SimpleMarketMaker(Agent):
    def __init__(self, agent_id, name, spread=0.05):
        super().__init__(agent_id, name)
        self.spread = spread

    def act(self, observation):
        best_bid = observation.get('best_bid', 100)
        best_ask = observation.get('best_ask', 102)
        mid_price = (best_bid + best_ask) / 2

        bid_price = mid_price - self.spread / 2
        ask_price = mid_price + self.spread / 2

        return {'bid_price': bid_price, 'ask_price': ask_price}

    def reset(self):
        super().reset()
class MarketTaker(Agent):
    def __init__(self, agent_id, name, aggressiveness=1.0):
        super().__init__(agent_id, name)
        self.aggressiveness = aggressiveness

    def act(self, observation):
        import random
        action = 'buy' if random.random() < 0.5 else 'sell'
        quantity = int(self.aggressiveness * random.randint(1, 10))
        return {'action': action, 'quantity': quantity}

    def reset(self):
        super().reset()
class RandomTrader(Agent):
    def __init__(self, agent_id, name):
        super().__init__(agent_id, name)

    def act(self, observation):
        import random
        action = random.choice(['buy', 'sell', 'hold'])
        quantity = random.randint(1, 10) if action != 'hold' else 0
        return {'action': action, 'quantity': quantity}

    def reset(self):
        super().reset()
