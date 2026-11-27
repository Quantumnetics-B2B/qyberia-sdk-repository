import unittest
from qyberia.compiler.transpiler import to_qasm
class TestQasm(unittest.TestCase):
    def test_qasm(self): self.assertIn('cx q[0],q[1];',to_qasm('qubits 2; cx 0, 1;'))
