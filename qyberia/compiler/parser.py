from .lexer import tokenize
from .ast import Program, Instruction

def parse(source: str) -> Program:
    t=tokenize(source); pos=0
    def take(expected=None):
        nonlocal pos
        if pos>=len(t): raise SyntaxError("Unexpected end of input")
        v=t[pos]; pos+=1
        if expected is not None and v!=expected: raise SyntaxError(f"Expected {expected}, got {v}")
        return v
    take('qubits')
    try: n=int(take())
    except ValueError: raise SyntaxError('Expected qubit count') from None
    if not 1<=n<=16: raise ValueError('Simulator supports 1..16 qubits')
    take(';'); instructions=[]
    while pos<len(t):
        op=take()
        if op not in ('h','x','cx','measure'): raise SyntaxError(f'Unknown instruction: {op}')
        try: a=int(take())
        except ValueError: raise SyntaxError('Expected qubit index') from None
        args=(a,)
        if op=='cx':
            take(',')
            try: b=int(take())
            except ValueError: raise SyntaxError('Expected target index') from None
            args=(a,b)
        take(';')
        if any(i<0 or i>=n for i in args) or len(set(args))!=len(args): raise ValueError('Invalid qubit index or duplicate target')
        instructions.append(Instruction(op,args))
    return Program(n,tuple(instructions))
