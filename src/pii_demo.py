"""Demonstrate local PII detection and anonymization with Microsoft Presidio."""

import argparse
from pathlib import Path

import yaml
from presidio_analyzer import AnalyzerEngine
from presidio_analyzer.nlp_engine import NlpEngineProvider
from presidio_anonymizer import AnonymizerEngine

ROOT = Path(__file__).resolve().parents[1]
SAMPLE_TEXT = "Contact Jane Smith at jane.smith@example.com or 212-555-0100."


def anonymize_sample(environment: str, text: str = SAMPLE_TEXT) -> str:
    config_path = ROOT / "config" / "environments" / f"{environment}.yaml"
    with config_path.open(encoding="utf-8") as config_file:
        config = yaml.safe_load(config_file)

    nlp_configuration = {
        "nlp_engine_name": "spacy",
        "models": [{"lang_code": config["language"], "model_name": "en_core_web_sm"}],
    }
    nlp_engine = NlpEngineProvider(nlp_configuration=nlp_configuration).create_engine()
    analyzer = AnalyzerEngine(
        nlp_engine=nlp_engine, supported_languages=[config["language"]]
    )
    results = analyzer.analyze(
        text=text,
        entities=config["entities"],
        language=config["language"],
    )
    return AnonymizerEngine().anonymize(text=text, analyzer_results=results).text


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--environment", choices=("dev", "sit", "uat", "prod"), default="dev")
    parser.add_argument("--text", default=SAMPLE_TEXT, help="Text to anonymize; avoid real personal data")
    args = parser.parse_args()
    print(anonymize_sample(args.environment, args.text))


if __name__ == "__main__":
    main()
