from dataclasses import dataclass
from typing import Callable
@dataclass
class Agent:
    name: str
    action: Callable[[dict], dict]
    def execute(self, payload: dict, policy):
        policy.authorize(self.name)
        return self.action(dict(payload))
