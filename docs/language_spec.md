# Qyberia DSL v0.1
Grammar: `qubits INTEGER;` followed by zero or more `h INTEGER;`, `x INTEGER;`, `cx INTEGER, INTEGER;`, `measure INTEGER;`. Qubit indices are zero-based. Only terminal measurements supported. Statevector capped at 16 qubits.
