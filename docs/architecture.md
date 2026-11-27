# Architecture
Lexer → parser → AST → Circuit → simulator or OpenQASM 2 export. Agent runtime uses explicit allowlists and local callback functions. Integrate with Quantumπetics through a separately authenticated server adapter; do not embed API secrets in client-side code. LLVM/QIR, PQC, hardware execution and MCP are future integrations, not implemented.
