# Integrations and project handoffs

All eight portals offer Apps & AI, Data workspace, Project brief and Outreach views after normal sign-in.

## Data workspace

Import CSV/JSON files, or public HTTPS sources that permit browser imports. Records retain source and import-time fields. Projects support up to 8 sources, 5,000 rows / 2 MB per source and 20,000 total records.

Optional duplicate handling uses a selected field. Email keys compare case-insensitively. Later sources can fill blank values; the first nonempty value is retained when values conflict. Review the conflict count before use. Rows without a key remain separate.

A preview shows 25 matching rows, up to 10 source fields and provenance. CSV/JSON exports include all matching records and fields. CSV exports neutralize spreadsheet formula prefixes.

Working data remains in current page memory. Save a project bundle before leaving, then restore it in the same Gateway/agency scope. Agency bundles cannot restore under a different agency.

## App handoffs

Provider links open external workspaces and send no project data automatically. Users sign into their own provider accounts and choose which brief or export to attach. Direct account synchronization requires registered OAuth provider apps, per-customer authorization and server-side adapters.

## Outreach

Draft text uses the information entered. No email, LinkedIn message or other communication is sent. An audience export requires a valid unique email address, positive permission and user review. Unsubscribed or suppressed records are excluded.

## Example

An authorized CRM CSV and project spreadsheet JSON can be combined, searched and exported. The project brief describes the desired outcome, audience, constraints and deliverable. Source records are not embedded in that brief by default.
