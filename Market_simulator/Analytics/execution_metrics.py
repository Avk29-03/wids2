
import pandas as pd 
import numpy as np

def total_volume(tape_df: pd.DataFrame):
    return tape_df.qty.sum()


def trade_returns(tape_df: pd.DataFrame):
    return tape_df.price.pct_change()
def trade_log_returns(tape_df: pd.DataFrame):
    return np.log(tape_df.price).diff()


def trade_price_volatility(tape_df: pd.DataFrame):
    returns = trade_log_returns(tape_df)
    return returns.std()




def twap(tape_df: pd.DataFrame, freq="1s"):
    s = tape_df.set_index("timestamp").price.resample(freq).mean()
    return s.mean()

def vwap(tape_df: pd.DataFrame):
    return (tape_df.price * tape_df.qty).sum() / tape_df.qty.sum()
def trade_price_vol(tape_df: pd.DataFrame):
    return tape_df.price.pct_change().std()




