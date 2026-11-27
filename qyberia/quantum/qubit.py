from dataclasses import dataclass
@dataclass(frozen=True)
class Qubit:
    index: int
