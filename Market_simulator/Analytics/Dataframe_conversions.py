import pandas as pd
from Data.L2_snapshot import L2Snapshot
from Data.L1_snapshot import L1Snapshot
from Data.Tape import Tape
from dataclasses import asdict
import pandas as pd

def tape_to_df(tape: Tape) -> pd.DataFrame:
    rows = [asdict(trade) for trade in tape.get_tape()]
    if not rows:
        return pd.DataFrame(
            columns=[
                "trade_id", "buy_order_id", "buyer_id",
                "sell_order_id", "seller_id",
                "price", "qty", "timestamp"
            ]
        ).set_index(pd.Index([], name="timestamp"))
    df = pd.DataFrame(rows)

    if df.empty:
        return df
    required = {"timestamp", "price", "qty"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing tape columns: {missing}")
    df = df.set_index("timestamp")
    df.sort_index(inplace=True)

    return df
def l1_to_df(l1_snapshots: tuple[L1Snapshot]) -> pd.DataFrame:
    rows = [asdict(s) for s in l1_snapshots]
    df = pd.DataFrame(rows)
    if df.empty:
        return df
    df = df.set_index("timestamp")
    df.sort_index(inplace=True)
    return df
def l2_to_df(l2_snapshots: tuple[L2Snapshot]) -> pd.DataFrame:
    rows = []
    for snap in l2_snapshots:
        for p, q in snap.bidlevels:
            rows.append({
                "timestamp": snap.timestamp,
                "side": "B",
                "price": p,
                "size": q
            })
        for p, q in snap.asklevels:
            rows.append({
                "timestamp": snap.timestamp,
                "side": "S",
                "price": p,
                "size": q
            })
    if not rows:
        return pd.DataFrame(columns=["side", "price", "size"]).set_index(
            pd.Index([], name="timestamp")
        )
    
    df = pd.DataFrame(rows)
    df = df.set_index("timestamp").sort_index()
    return df