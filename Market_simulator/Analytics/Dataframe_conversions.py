import pandas as pd
from Data.L2_snapshot import L2Snapshot
from Data.L1_snapshot import L1Snapshot
from Data.Tape import Tape

def tape_to_df(tape: Tape):
    df = pd.DataFrame([t.__dict__() for t in tape.get_tape()])
    return df.set_index('timestamp')
def l1_to_df(l1_snapshots: tuple[L1Snapshot]) -> pd.DataFrame:
    df = pd.DataFrame([s.__dict__() for s in l1_snapshots])
    return df.set_index("timestamp")
def l2_to_df(l2_snapshots: tuple[L2Snapshot]) -> pd.DataFrame:
    rows = []
    for snap in l2_snapshots:
        for p, q in snap.bid_levels:
            rows.append({
                "timestamp": snap.timestamp,
                "side": "B",
                "price": p,
                "size": q
            })
        for p, q in snap.ask_levels:
            rows.append({
                "timestamp": snap.timestamp,
                "side": "S",
                "price": p,
                "size": q
            })
    return pd.DataFrame(rows).set_index("timestamp")
