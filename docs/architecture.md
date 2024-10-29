# Architecture

A read-only, policy-driven cloud security posture scanner for normalized AWS, Azure and GCP asset inventories. It evaluates exposure, encryption, logging, identity and resilience controls, then produces auditable findings.

The runtime follows a small pipeline: input adapter -> normalized asset model -> rule registry -> evaluator -> risk scoring -> deduplication -> report writer. Each stage is deterministic and independently testable.

## Trust boundaries

Input inventories are untrusted. Parsing validates types and limits payload sizes. Rule implementations are pure functions over normalized data. Report writers escape HTML and avoid embedding credentials. External integrations are intentionally represented by mock connectors.
