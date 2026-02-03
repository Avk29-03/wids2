import pandas as pd
import numpy as np
def total_depth(l2_df):
    return l2_df.groupby(["timestamp", "side"]).size.sum().unstack()
def depth_near_touch(l2_df, n_levels=3):
    def top_n(group):
        return group.sort_values(
            "price",
            ascending=(group.side.iloc[0] == "S")
        ).head(n_levels).size.sum()

    return (
        l2_df
        .groupby(["timestamp", "side"])
        .apply(top_n)
        .unstack()
    )
def order_book_imbalance(l2_df):
    depth = (
        l2_df.groupby(["timestamp", "side"]).size.sum().unstack()
    )
    return (depth["B"] - depth["S"]) / (depth["B"] + depth["S"])

def depth_weighted_mid(l2_df):
    bid = l2_df[l2_df.side == "B"]
    ask = l2_df[l2_df.side == "S"]

    bid_px = (bid.price * bid.size).groupby(bid.timestamp).sum()
    bid_sz = bid.size.groupby(bid.timestamp).sum()

    ask_px = (ask.price * ask.size).groupby(ask.timestamp).sum()
    ask_sz = ask.size.groupby(ask.timestamp).sum()

    return (bid_px / bid_sz + ask_px / ask_sz) / 2
def book_slope(l2_df):
    def slope(group):
        return np.polyfit(
            group.price.values,
            group.size.values,
            1
        )[0]

    return l2_df.groupby(["timestamp", "side"]).apply(slope).unstack()

def liquidity_asymmetry(l2_df):
    slope = book_slope(l2_df)
    return slope["B"] - slope["S"]

