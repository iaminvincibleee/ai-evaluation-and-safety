"""Score a synthetic RAG example with Ragas model-based metrics."""

from datasets import Dataset
from ragas import evaluate
from ragas.metrics import answer_relevancy, faithfulness


def main() -> None:
    dataset = Dataset.from_dict(
        {
            "question": ["What is the capital of France?"],
            "answer": ["Paris is the capital of France."],
            "contexts": [["France is a country in Europe. Its capital city is Paris."]],
            "ground_truth": ["Paris"],
        }
    )
    result = evaluate(dataset, metrics=[faithfulness, answer_relevancy])
    print(result)


if __name__ == "__main__":
    main()
