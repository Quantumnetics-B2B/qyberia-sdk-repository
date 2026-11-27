import argparse
from pathlib import Path
from .compiler.transpiler import to_qasm
from .runtime.interpreter import run

def main():
    p=argparse.ArgumentParser(prog='qyb')
    p.add_argument('command',choices=['run','compile'])
    p.add_argument('file',type=Path)
    p.add_argument('--shots',type=int,default=1024)
    args=p.parse_args(); source=args.file.read_text(encoding='utf-8')
    if args.command=='compile': print(to_qasm(source),end='')
    else: print(run(source,shots=args.shots))
if __name__=='__main__': main()
