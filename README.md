# Software Supply Chain Audit

Compare a simplified package inventory against a fictional advisory feed, identify affected exact versions and prioritize remediation by severity.

## Run

```sh
python analyze.py sample.json
python -m unittest -v
```

Python 3.10+; no third-party dependencies. Inputs are fictional. This is an AI-assisted learning prototype, not a production tool.

## Sample output

The fictional advisory covers version 1.0 and lists 1.1 as the fix. Supply affected_versions as an array of strings. A single string could accidentally match a shorter version as a substring.

```json
[
  {
    "package": "fictional-parser",
    "version": "1.0",
    "advisory": "DEMO-001",
    "severity": 8.1,
    "fixed_version": "1.1"
  }
]
```

## Expected result

One affected package in the sample. Advisory IDs and packages are fictional.

## Limitations

Not a live vulnerability scanner or real advisory database. Only exact versions are matched; no ecosystem-specific version ranges, transitive dependency analysis or exploitability assessment. Future work: use official OSV queries with real lockfiles and support ecosystem-specific version comparison.
