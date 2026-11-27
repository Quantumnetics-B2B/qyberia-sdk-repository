import unittest
from qyberia.compiler.lexer import tokenize
class TestLexer(unittest.TestCase):
    def test_tokens(self): self.assertEqual(tokenize('qubits 2; h 0;'),['qubits','2',';','h','0',';'])
