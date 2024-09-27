# CloudScope Atlas

> Multi-cloud posture management and misconfiguration detection

A read-only, policy-driven cloud security posture scanner for normalized AWS, Azure and GCP asset inventories. It evaluates exposure, encryption, logging, identity and resilience controls, then produces auditable findings.

## What is included

- A Python 3.11+ command-line scanner with deterministic, local fixture-based operation.
- Twelve focused policy rules, severity scoring, deduplication and JSON/Markdown/HTML reports.
- Sample inventories, policy profiles, tests, Docker support and GitHub Actions workflows.
- Read-only demo connectors; no cloud credentials or external service access are required.

## Quick start

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows: .venv\Scripts\activate
pip install -e .
python -m cloudscope_atlas scan --input examples/sample_assets.json --output reports/latest.json
python -m cloudscope_atlas scan --input examples/sample_assets.json --format markdown
python -m unittest discover -s tests -v
```

## Input format

The scanner accepts a JSON array of assets. Each asset has `id`, `type`, `name` and an `attributes` object. The included sample is synthetic and intentionally contains findings.

## Safety and scope

This project is designed for defensive assessment of assets you own or are authorized to review. The default connectors are mock/local readers and do not connect to cloud accounts, alter infrastructure, exploit services or collect credentials. Validate findings with the relevant provider and application owners before remediation.

## Development

See `docs/` for architecture, threat model, configuration, deployment and testing guidance. Run `ruff check .` and `python -m unittest discover -s tests` before opening a pull request.

## Project status

This is a portfolio-quality starter implementation, not a certified production security product. Cloud-provider API integrations, enterprise authentication and large-scale distributed execution require environment-specific engineering and review.
