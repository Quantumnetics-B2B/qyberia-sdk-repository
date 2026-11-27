import unittest
from qyberia.compiler.parser import parse
class TestParser(unittest.TestCase):
    def test_parse(self): self.assertEqual(len(parse('qubits 2; h 0; cx 0, 1;').instructions),2)
    def test_invalid(self):
        with self.assertRaises(ValueError): parse('qubits 2; cx 0, 0;')
