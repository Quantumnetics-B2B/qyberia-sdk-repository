from dataclasses import dataclass
@dataclass(frozen=True)
class SecurityPolicy:
    allowed_agents: frozenset[str]
    def authorize(self, name: str):
        if name not in self.allowed_agents: raise PermissionError(f'Agent {name} not authorized')
