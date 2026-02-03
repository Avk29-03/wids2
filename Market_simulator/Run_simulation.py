import random
import numpy as np
from Market.Orderbook.Order import Order
from Market.Event_sim.Events import EventType
from Market.Environment.Market_environment import MarketEnvironment
from Market.Event_sim.Event_scheduler import EventScheduler
from Analytics.Dataframe_conversions import tape_to_df, l1_to_df, l2_to_df
from Analytics.execution_metrics import vwap
from Analytics.quote_metrics import mid_price_volatility
from Analytics.depth_metrics import order_book_imbalance
from Visualizer.plotting import generate_report
from Market.Orderbook.Enum import OrderType

from Analytics.Validations import validate_all
def generate_random_orders(n, base_price, price_std, qty_dist):
    orders = []
    for i in range(n):
        timestamp = random.uniform(0, 225000)
        side = random.choice(["B", "S"])
        price = max(1, int(random.gauss(base_price, price_std)))
        if qty_dist == "lognormal":
            qty = max(1, int(random.lognormvariate(1, 0.5)))
        else:
            qty = random.randint(1, 100)
        order_type = random.choices([1, 2], weights=[0.8, 0.2])[0]  # 1 for market, 2 for limit
        if order_type == 2:
            price = 0  # price is irrelevant for market orders
        order = Order(id= i, timestamp=timestamp, agent_id = random.randint(1,50),side=side, price=price, qty=qty, order_type= OrderType(order_type))
        orders.append(order)
    orders.sort(key=lambda o: o.timestamp)
    return orders
def run_simulation(seed=42):
    random.seed(seed)
    np.random.seed(seed)
    env = MarketEnvironment()
    scheduler = env.scheduler
    #env.attach_scheduler(scheduler)
    orders = generate_random_orders(n=1000,base_price=100,price_std=1.0, qty_dist="lognormal")
    for order in orders:
        scheduler.schedule_event(event_time=order.timestamp,event_type=EventType.ORDER_ARRIVAL,payload=order)
    scheduler.run()
    tape = env.tape
    l1_snaps = env.l1_snapshots
    l2_snaps = env.l2_snapshots
    tape_df = tape_to_df(tape)
    l1_df   = l1_to_df(l1_snaps)
    l2_df   = l2_to_df(l2_snaps)
    validate_all(tape_df, l1_df, l2_df)

   

    generate_report(
        tape_df=tape_df,
        l1_df=l1_df,
        l2_df=l2_df,
        filename="simulation_report.pdf"

    )

if __name__ == "__main__":
    run_simulation()


    