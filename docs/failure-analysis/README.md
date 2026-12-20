# Historical decoder analysis

The [current trajectory audit](../trajectory-review/) covers the full score archive. This earlier decoder study used a single primary label. Its population and method differ.

[Open the report](https://quantum-agent-bench.pages.dev/analysis/) or download the [offline copy](index.html).

## Read a trace

1. Filter by study, model configuration or task family. Each failure counts once by area, class and primary cause. A rollout can fail several checks.
2. Select a failed check. Compare the grader result with its threshold, then trace the submitted decision back to the last relevant recorded step.
3. Mark any gap in the evidence. A related excerpt is a search result. Establishing causation requires a controlled comparison.

The grader determines joint pass rates. Reviewers label the trajectory separately. The two views can disagree.

## Coverage

The report retains 704 historical decoder records. The fresh-seed view counts the 56 early replication results once. The public traces show a development case and a moving fault. Additional decoder evaluations do not change the original study totals.

Earlier reviews sometimes truncated long outputs. Some recovered records lack full checksums. Replication reviews preserve the middle of each output and flag possible missing tails after budget stops.

## Refresh from a verified snapshot

Run after the results and trajectory audit record the same snapshot.

    uv run python scripts/failure_report.py PRIVATE_EVIDENCE_DIR docs/failure-analysis/index.html
    uv run python scripts/failure_report.py PRIVATE_EVIDENCE_DIR PUBLIC_REPORT.html --private-output /absolute/path/to/PRIVATE_REPORT.html

The public report uses grouped counts and two approved examples. Keep the private report outside the repository.
