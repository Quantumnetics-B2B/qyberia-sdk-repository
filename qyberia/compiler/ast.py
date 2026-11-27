from dataclasses import dataclass
@dataclass(frozen=True)
class Instruction:
    name: str
    args: tuple[int, ...]
@dataclass(frozen=True)
class Program:
    qubits: int
    instructions: tuple[Instruction, ...]
