# Qyberia SDK v0.1
Experimental quantum-classical SDK for Quantumπetics / Quantumnetics.

## Install
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -e .
python -m unittest discover -s tests -v
```

## Run
```bash
qyb run examples/bell_pair.qyb --shots 1000
qyb compile examples/bell_pair.qyb
```

## Python API
```python
from qyberia import Circuit, Simulator
c = Circuit(2).h(0).cx(0, 1).measure(0).measure(1)
print(Simulator(seed=42).run(c, shots=1000))
print(c.to_qasm())
```

Supported DSL instructions: `qubits N;`, `h Q;`, `x Q;`, `cx CONTROL, TARGET;`, `measure Q;`.
This release is a simulator and OpenQASM 2 exporter, not an LLVM compiler or hardware driver. Agents are local policy-checked callbacks; no autonomous network access is provided. Cryptographic operations must use separately vetted libraries.

## Quantumπetics developer resources

Qyberia is a research-preview toolkit from Quantumπetics (Quantumnetics). The official company developer organization is https://github.com/Quantumnetics-B2B.

- [Quantum computing guide](https://quantumnetics.com/quantum-computing.html)
- [Company website](https://quantumnetics.com/)
- [Developer capability map](docs/DEVELOPER_GUIDE.md)
- [Integrations and project handoffs](docs/INTEGRATIONS.md)
- [Repository rollout map](docs/REPOSITORY_ROLLOUT.md)

## Validation

The six existing unit tests, Bell-pair CLI example and OpenQASM compilation passed during release preparation. Physical quantum hardware execution and hosted model quality were not tested. No foundation-model weights are included or retrained.

## Source and license

Official source: https://github.com/Quantumnetics-B2B/qyberia-sdk-repository

Qyberia SDK v0.1 is released under the [MIT license](LICENSE). See [CONTRIBUTING.md](CONTRIBUTING.md) for development guidance and [SECURITY.md](SECURITY.md) for reporting concerns.
