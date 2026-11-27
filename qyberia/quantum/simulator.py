import math
import random
from collections import Counter
class Simulator:
    def __init__(self, seed=None): self.random=random.Random(seed)
    def run(self,circuit,shots=1024):
        if not isinstance(shots,int) or shots<1: raise ValueError('shots must be positive')
        n=circuit.qubits; state=[0j]*(1<<n); state[0]=1+0j
        measured=[]
        for op,*a in circuit.operations:
            if op=='measure': measured.append(a[0]); continue
            if op=='x':
                bit=1<<a[0]
                for i in range(len(state)):
                    if not i&bit: state[i],state[i|bit]=state[i|bit],state[i]
            elif op=='h':
                bit=1<<a[0]; k=1/math.sqrt(2)
                for i in range(len(state)):
                    if not i&bit:
                        x,y=state[i],state[i|bit]; state[i]=(x+y)*k; state[i|bit]=(x-y)*k
            elif op=='cx':
                cb,tb=1<<a[0],1<<a[1]
                for i in range(len(state)):
                    if i&cb and not i&tb: state[i],state[i|tb]=state[i|tb],state[i]
        probs=[abs(x)**2 for x in state]
        counts=Counter()
        for idx in self.random.choices(range(len(state)),weights=probs,k=shots):
            mask=sum(1<<q for q in measured)
            key=format(idx&mask,f'0{n}b')
            counts[key]+=1
        return dict(sorted(counts.items()))
