# Developer capability map

## Available now

Qyberia v0.1 supports a small quantum-classical DSL, a Python circuit API, a classical simulator, OpenQASM 2 export and local policy-checked agent callbacks. Read its source and language specification for exact supported instructions.

The AI Gateway provides QGen, Qmage, QVue and QMue studio interfaces. Availability and quality of hosted model generation depend on configured providers. This repository does not contain foundation-model weights or claim retraining.

Every client portal provides an Integrations & AI workspace. It combines authorized exports and produces project handoffs; external app cards do not establish OAuth connections.

## Development boundaries

- Public repositories: SDKs, examples, documentation and the company profile.
- Private repositories: Gateway application source, deployment configuration and internal tests.
- Production backend: customer and agency records, access policies and provider secrets; never source-control exported production records.

## Execution environments

Local SDK simulation and physical quantum hardware are distinct. A physical provider needs a separately configured account/backend and authorization. No live quantum hardware job is included in this release.

## Where to start

1. Read the quantum computing guide: https://quantumnetics.com/quantum-computing.html
2. Run the SDK's unit tests and Bell-pair example.
3. Retain source version, gates, inputs and sample settings with an experiment.
4. Use your client portal for project context, and review data before sharing it with another tool.

Current public information reflects the implemented interfaces. Roadmap items are future work, not current capabilities.
