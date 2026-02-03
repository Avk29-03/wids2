from Market.Orderbook.Trade import Trade
class Tape:
    def __init__(self):
        self.Trades = []
    def record_trade(self, trade: Trade):
        self.Trades.append(trade)
    def get_tape(self):
        return self.Trades
    def length(self):
        return len(self.Trades)
    def clear_tape(self):
        self.Trades = []