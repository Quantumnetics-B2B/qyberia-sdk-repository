import unittest
from qyberia.ai.agent import Agent
from qyberia.ai.secure import SecurityPolicy
class TestAgent(unittest.TestCase):
    def test_policy(self):
        a=Agent('sentinel',lambda x:{'ok':True})
        self.assertTrue(a.execute({},SecurityPolicy(frozenset({'sentinel'})))['ok'])
        with self.assertRaises(PermissionError): a.execute({},SecurityPolicy(frozenset()))
