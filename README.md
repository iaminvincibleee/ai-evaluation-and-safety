# AI Evaluation & Safety

A runnable privacy/safety example plus templates and scripts for evaluating LLM and RAG applications. The local Python demo detects and anonymizes sample PII with Microsoft Presidio; it does not send data to a model provider.

## Run the Presidio demo

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python -m spacy download en_core_web_sm
python -m src.pii_demo --environment dev
```

The script uses a synthetic sample sentence by default. Choose `dev`, `sit`, `uat`, or `prod` for non-secret settings. For containerized execution, build and run `Dockerfile`; it installs the English spaCy model during the image build.

## Run evaluation examples

Install optional evaluator packages with `pip install -r requirements-evaluation.txt`. The Ragas and DeepEval examples use model-based metrics and may make provider calls; configure credentials in your shell and use only synthetic sample data.

```bash
export OPENAI_API_KEY=...  # set locally; never commit this value
python examples/ragas_eval.py
python examples/deepeval_eval.py
```

- **Ragas**: `examples/ragas_eval.py` scores a small RAG example with faithfulness and answer relevance.
- **DeepEval**: `examples/deepeval_eval.py` evaluates answer faithfulness and relevance against retrieval context.
- **Promptfoo**: Node-based prompt/model regression tests; run `npm install` then `npm run eval`. The sample targets `gpt-4o-mini` and makes external API calls.
- **Presidio**: local PII detection/anonymization demonstration. This is a privacy tool, not an LLM-quality metric.

Automated scores are signals, not proof of safety. Use representative, versioned test data; document thresholds and inspect failure cases. Keep secrets and personal/sensitive data out of source control.
