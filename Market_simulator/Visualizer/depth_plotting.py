from Analytics.depth_metrics import order_book_imbalance

def plot_imbalance(l2_df, ax):
    imbalance = order_book_imbalance(l2_df)
    ax.plot(imbalance.index, imbalance)
    ax.axhline(0, linestyle="--")
    ax.set_title("Order Book Imbalance")
