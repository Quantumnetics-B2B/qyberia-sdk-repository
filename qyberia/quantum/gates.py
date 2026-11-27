class Circuit:
    def __init__(self, qubits: int):
        if not 1<=qubits<=16: raise ValueError('Supported qubits: 1..16')
        self.qubits=qubits; self.operations=[]
    def _add(self, op, *indices):
        if any(not isinstance(i,int) or i<0 or i>=self.qubits for i in indices) or len(set(indices))!=len(indices):
            raise ValueError('Invalid qubit indices')
        if self.operations and self.operations[-1][0]=='measure' and op!='measure':
            raise ValueError('Gates after measurement are not supported')
        self.operations.append((op,*indices)); return self
    def h(self,q): return self._add('h',q)
    def x(self,q): return self._add('x',q)
    def cx(self,c,t): return self._add('cx',c,t)
    def measure(self,q): return self._add('measure',q)
    def to_qasm(self):
        lines=['OPENQASM 2.0;', 'include "qelib1.inc";',f'qreg q[{self.qubits}];',f'creg c[{self.qubits}];']
        for op,*a in self.operations:
            if op=='measure': lines.append(f'measure q[{a[0]}] -> c[{a[0]}];')
            elif op=='cx': lines.append(f'cx q[{a[0]}],q[{a[1]}];')
            else: lines.append(f'{op} q[{a[0]}];')
        return '\n'.join(lines)+'\n'
