def plot_spread(l1_df, ax):
    ax.plot(l1_df.index, l1_df.spread)
    ax.set_title("Bid–Ask Spread")
    ax.set_ylabel("Spread")


def plot_mid_price(l1_df, ax):
    ax.plot(l1_df.index, l1_df.mid_price)
    ax.set_title("Mid Price")
    ax.set_ylabel("Price")
