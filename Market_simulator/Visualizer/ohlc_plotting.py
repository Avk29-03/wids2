

def plot_candles(ohlc, ax):
    for t, row in ohlc.iterrows():
        color = "green" if row.close >= row.open else "red"
        ax.plot([t, t], [row.low, row.high], color=color)
        ax.plot([t, t], [row.open, row.close], linewidth=5, color=color)

    ax.set_title("Price (OHLC)")
    ax.set_ylabel("Price")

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

def build_volume(tape_df, freq="1min"):
    return (
        tape_df
        .set_index("timestamp")["qty"]
        .resample(freq)
        .sum()
    )


def plot_candles(ohlc, ax):
    for t, row in ohlc.iterrows():
        color = "green" if row.close >= row.open else "red"
        ax.plot([t, t], [row.low, row.high], color=color)
        ax.plot([t, t], [row.open, row.close],
                linewidth=5, color=color)

    ax.set_title("Price (OHLC)")
    ax.set_ylabel("Price")


def plot_volume(volume, ax):
    ax.bar(volume.index, volume.values)
    ax.set_title("Traded Volume")
    ax.set_ylabel("Quantity")

