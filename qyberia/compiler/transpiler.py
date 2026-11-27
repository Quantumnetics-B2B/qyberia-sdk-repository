from .parser import parse
from ..quantum.gates import Circuit

def to_circuit(source: str) -> Circuit:
    p=parse(source); c=Circuit(p.qubits)
    for ins in p.instructions: getattr(c,ins.name)(*ins.args)
    return c

def to_qasm(source: str) -> str:
    return to_circuit(source).to_qasm()
