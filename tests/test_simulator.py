import unittest
from qyberia import Circuit, Simulator
class TestSimulator(unittest.TestCase):
    def test_bell(self):
        counts=Simulator(seed=1).run(Circuit(2).h(0).cx(0,1).measure(0).measure(1),shots=500)
        self.assertEqual(set(counts),{'00','11'})
        self.assertEqual(sum(counts.values()),500)
