class Scheduler:
    def __init__(self, policy): self.policy=policy
    def run(self, agent, payload): return agent.execute(payload,self.policy)
