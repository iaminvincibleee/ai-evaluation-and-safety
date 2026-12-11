"""Evaluate one synthetic answer with DeepEval LLM-based metrics."""

from deepeval import evaluate
from deepeval.metrics import AnswerRelevancyMetric, FaithfulnessMetric
from deepeval.test_case import LLMTestCase


def main() -> None:
    test_case = LLMTestCase(
        input="What is the capital of France?",
        actual_output="Paris is the capital of France.",
        expected_output="Paris",
        retrieval_context=["France is a country in Europe. Its capital city is Paris."],
    )
    results = evaluate(
        test_cases=[test_case],
        metrics=[FaithfulnessMetric(threshold=0.7), AnswerRelevancyMetric(threshold=0.7)],
    )
    print(results)


if __name__ == "__main__":
    main()
