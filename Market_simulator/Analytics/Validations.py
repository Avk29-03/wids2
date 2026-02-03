from Analytics.execution_metrics import vwap,trade_price_volatility

from Analytics.quote_metrics import mid_price_volatility

from Analytics.depth_metrics import order_book_imbalance
def validate_structural(tape_df, l1_df, l2_df):
    # Tape 
    valid_rows = l1_df.best_bid_price.notna() & l1_df.best_ask_price.notna()
    if valid_rows.any():
        assert (l1_df.loc[valid_rows, "best_ask_price"] >
                l1_df.loc[valid_rows, "best_bid_price"]).all(), "Crossed book"
    '''assert (tape_df["price"] > 0).all(), "Non-positive trade price"
    assert (tape_df["qty"] > 0).all(), "Non-positive trade quantity"'''

    # L1
    assert (l1_df["best_ask_price"] > l1_df["best_bid_price"]).all(), "Crossed book"
    assert (l1_df["spread"] >= 0).all(), "Negative spread"
    assert l1_df["mid_price"].between(
        l1_df["best_bid_price"], l1_df["best_ask_price"]
    ).all(), "Mid outside bid-ask"

    # L2
    assert (l2_df["size"] > 0).all(), "Non-positive depth"
    assert l2_df["side"].isin(["B", "S"]).all(), "Invalid L2 side"

def validate_execution_metrics(tape_df):
    v = vwap(tape_df)

    assert tape_df["price"].min() <= v <= tape_df["price"].max(), \
        "VWAP outside trade price range"
def validate_microstructure_consistency(tape_df, l1_df):
    trade_vol = trade_price_volatility(tape_df)
    mid_vol   = mid_price_volatility(l1_df)

    assert mid_vol < trade_vol, \
        "Mid-price volatility exceeds trade-price volatility"
def validate_depth_metrics(l2_df):
    imbalance = order_book_imbalance(l2_df)

    assert imbalance.between(-1, 1).all(), \
        "Order book imbalance outside [-1, 1]"
def validate_all(tape_df, l1_df, l2_df):
    validate_structural(tape_df, l1_df, l2_df)
    validate_execution_metrics(tape_df)
    validate_microstructure_consistency(tape_df, l1_df)
    validate_depth_metrics(l2_df)














