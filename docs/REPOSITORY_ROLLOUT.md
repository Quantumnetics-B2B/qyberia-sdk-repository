# Quantumπetics developer repositories

Company GitHub home: https://github.com/Quantumnetics-B2B

## Current public SDK repository

https://github.com/Quantumnetics-B2B/qyberia-sdk-repository contains the Qyberia SDK source, examples, tests, MIT license and developer documentation. It runs locally with a classical simulator.

The public website links to this source repository and the company developer organization. No production customer or agency records are part of this SDK.

## Repository boundaries

| Repository area | Visibility | Purpose |
| --- | --- | --- |
| Qyberia SDK | Public | Source, examples, tests and developer docs |
| Organization profile and broader developer resources | Public when published | Company introduction and discoverable documentation |
| Gateway application source | Private | Website and client-portal application code |
| Production records and provider credentials | Outside source control | Authorized backend data and secrets |

Private application repositories and automatic Base44 source synchronization require separate configuration. This public SDK repository does not establish synchronization for the Gateway applications.

## Release practices

Inspect the current branch before writing, preserve existing work, run the SDK tests and examples, and use the exact source commit when reproducing an experiment. Review changes before importing them into a production application. Future roadmap items are not current capabilities.
