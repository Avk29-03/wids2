from dataclasses import dataclass
@dataclass(frozen=True)
class L2Snapshot:
    timestamp: float
    bidlevels: tuple[tuple[float,int]]
    asklevels: tuple[tuple[float,int]]