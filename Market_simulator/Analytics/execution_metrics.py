import Dataframe_conversions
import pandas as pd 
import numpy as np
def build_ohlc(tape_df, freq="1min"):
    ohlc = (
        tape_df
        .set_index("timestamp")["price"]
        .resample(freq)
        .ohlc()
        .dropna()
    )
    assert (ohlc["low"] <= ohlc["high"]).all() 
    return ohlc
def total_volume(tape_df: pd.DataFrame):
    return tape_df.qty.sum()


def trade_returns(tape_df: pd.DataFrame):
    return tape_df.price.pct_change()
def trade_log_returns(tape_df: pd.DataFrame):
    return np.log(tape_df.price).diff()


def trade_price_volatility(tape_df: pd.DataFrame):
    returns = trade_log_returns(tape_df)
    return returns.std()

def avg_trade_size(tape_df: pd.DataFrame):
    return tape_df.qty.mean()



def twap(tape_df: pd.DataFrame, freq="1s"):
    s = tape_df.set_index("timestamp").price.resample(freq).mean()
    return s.mean()

def vwap(tape_df: pd.DataFrame):
    return (tape_df.price * tape_df.qty).sum() / tape_df.qty.sum()
def trade_price_vol(tape_df: pd.DataFrame):
    return tape_df.price.pct_change().std()


def trade_count(tape_df: pd.DataFrame):
    return len(tape_df)
def trades_per_second(tape_df: pd.DataFrame):
    duration = tape_df.timestamp.max() - tape_df.timestamp.min()
    return len(tape_df) / duration



def volume_profile(tape_df: pd.DataFrame, bin_size):
    bins = (tape_df.price / bin_size).round() * bin_size
    return tape_df.groupby(bins).qty.sum()


