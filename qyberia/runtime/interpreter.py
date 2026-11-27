from ..compiler.transpiler import to_circuit
from ..quantum.simulator import Simulator

def run(source: str, shots=1024, seed=None):
    return Simulator(seed=seed).run(to_circuit(source),shots=shots)
