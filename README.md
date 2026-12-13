# Software Supply Chain Audit

Compare a simplified package inventory against a fictional advisory feed, identify affected exact versions and prioritize remediation by severity.

## Run

```sh
python analyze.py sample.json
python -m unittest -v
```

Python 3.10+; no third-party dependencies. Inputs are fictional. This is an AI-assisted learning prototype, not a production tool.

## Expected result

One affected package in the sample. Advisory IDs and packages are fictional.

## Limitations

Not a live vulnerability scanner or real advisory database. Only exact versions are matched; no ecosystem-specific version ranges, transitive dependency analysis or exploitability assessment. Future work: use official OSV queries with real lockfiles and support ecosystem-specific version comparison.
