# AI Evaluation & Safety

A runnable privacy/safety example plus templates for evaluating LLM and RAG applications. The local Python demo detects and anonymizes sample PII with Microsoft Presidio; it does not send data to a model provider.

## Run the Presidio demo

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python -m spacy download en_core_web_sm
python -m src.pii_demo --environment dev
```

The script uses a synthetic sample sentence by default. Choose `dev`, `sit`, `uat`, or `prod` for non-secret settings. For containerized execution, build and run `Dockerfile`; it installs the English spaCy model during the image build.

## Evaluation tools

- **Ragas**: optional RAG metric examples; install `requirements-evaluation.txt`.
- **DeepEval**: optional LLM test framework; install `requirements-evaluation.txt`.
- **Promptfoo**: Node-based prompt/model regression tests; run `npm install` then `npm run eval`. Configure a provider API key in your shell; never commit it. The sample targets `gpt-4o-mini` and makes external API calls.
- **Presidio**: local PII detection/anonymization demonstration. This is a privacy tool, not an LLM-quality metric.

Automated scores are signals, not proof of safety. Use representative, versioned test data; document thresholds and inspect failure cases. Keep secrets and personal/sensitive data out of source control.
