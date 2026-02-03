import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

from .ohlc_plotting import (
    build_ohlc, build_volume,
    plot_candles, plot_volume
)
from .quote_plots import plot_spread, plot_mid_price


def generate_report(tape_df, l1_df, l2_df=None,
                    filename="simulation_report.pdf"):

    with PdfPages(filename) as pdf:

        # Page 1: OHLC + Volume
        fig, axs = plt.subplots(2, 1, figsize=(10, 8), sharex=True)

        ohlc = build_ohlc(tape_df)
        volume = build_volume(tape_df)

        plot_candles(ohlc, axs[0])
        plot_volume(volume, axs[1])

        pdf.savefig(fig)
        plt.close(fig)

        # Page 2: Spread + Mid
        fig, axs = plt.subplots(2, 1, figsize=(10, 8), sharex=True)

        plot_spread(l1_df, axs[0])
        plot_mid_price(l1_df, axs[1])

        pdf.savefig(fig)
        plt.close(fig)
