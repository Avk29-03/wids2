import pandas as pd
import numpy as np
def mean_spread(l1_df):
    return l1_df.spread.mean()
def median_spread(l1_df):
    return l1_df.spread.median()


def mid_log_returns(l1_df):
    return np.log(l1_df.mid_price).diff()

def mid_price_volatility(l1_df):
    returns = mid_log_returns(l1_df)
    return returns.std()

def mid_log_returns(l1_df):
    return np.log(l1_df.mid_price).diff()

def quote_change_rate(l1_df):
    bid_changes = l1_df.best_bid.diff().ne(0).sum()
    ask_changes = l1_df.best_ask.diff().ne(0).sum()
    duration = l1_df.timestamp.iloc[-1] - l1_df.timestamp.iloc[0]
    return (bid_changes + ask_changes) / duration

def spread_volatility(l1_df):
    return l1_df.spread.std()


def spread_distribution(l1_df):
    return l1_df.spread.value_counts(normalize=True)
def time_weighted_mid(l1_df):
    return l1_df.mid_price.mean()
def time_weighted_mid(l1_df):
    return l1_df.mid_price.mean()

