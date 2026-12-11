# AI Evaluation & Safety

A portfolio of repeatable evaluations for LLM and RAG applications. The examples combine quality checks with practical safeguards and make test sets, thresholds, and known limitations explicit.

## Tooling examples

- **Ragas** — evaluate RAG quality with metrics such as context precision/recall and response faithfulness, using a documented evaluation dataset.
- **Promptfoo** — run prompt/model comparisons and test cases; explore safety and red-team checks in a controlled environment.
- **DeepEval** — define automated LLM tests and regression checks for application behavior.
- **Microsoft Presidio** — detect and anonymize personally identifiable information in sample inputs and outputs. Presidio is a privacy tool, not an LLM quality metric; use it as one component of a safety workflow.

## Evaluation principles

Prefer representative, versioned test data; track model and prompt versions; report metric definitions and failure examples; and do not treat automated scores as proof of safety. Use synthetic data for demonstrations and never publish personal or sensitive evaluation data.
