# Provider Run Evidence

Normalize fake Modal, EC2, SageMaker, and Databricks states while flagging stale observations.

## Engineering question

How can operations compare run evidence from multiple providers without pretending stale status is current?

## What it demonstrates

- provider-specific state normalization
- evidence timestamps and freshness gates
- terminal-state detection
- stable run ordering across providers

## Run it

Requires Python 3.10+.

```bash
python -m unittest discover -s tests -v
PYTHONPATH=src python -m provider_run_evidence
```

The demo prints deterministic JSON that can be inspected or used as a CI
artifact.

## Limitations

- provider records are generated fixtures and no API is called
- log retrieval, retries, and incident response remain separate adapters

## CI

A tested GitHub Actions definition is included at `ci/github-actions.yml`.
Move it to `.github/workflows/ci.yml` to activate hosted CI. It is kept as a
template because the current GitHub CLI credential cannot modify workflow
files without an additional account authorization.

## Clean-room statement

This is newly written open-source code using synthetic inputs and generic
identifiers. It contains no employer source, private data, production
configuration, credentials, internal resource identifiers, or private
benchmark results.

## License

MIT
