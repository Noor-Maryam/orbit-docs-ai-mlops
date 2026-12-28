
import csv
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import mlflow
from app.model import classify_topic

mlflow.set_tracking_uri("sqlite:///mlflow.db")
mlflow.set_experiment("Orbit-Docs-AI-Experiments")

with open("data/golden_dataset.csv", encoding="utf-8") as f:
    dataset = list(csv.DictReader(f))

for version in ["1.0.0", "1.1.0"]:
    correct = 0
    covered = 0

    with mlflow.start_run(run_name=f"version-{version}"):
        for case in dataset:
            predicted = classify_topic(case["question"], version)
            expected = case["expected_topic"]

            if predicted == expected:
                correct += 1
            if predicted is not None:
                covered += 1

        accuracy = correct / len(dataset)
        coverage = covered / len(dataset)

        mlflow.log_params({
            "model_version": version,
            "dataset_version": "golden-v1",
            "prompt_version": "rule-based-v1",
            "code_version": "1.0.0",
            "total_cases": len(dataset)
        })

        mlflow.log_metrics({
            "accuracy": accuracy,
            "coverage": coverage
        })

        mlflow.log_artifact("data/golden_dataset.csv")

        mlflow.log_text(
            f"Model version: {version}\\n"
            f"Accuracy: {accuracy}\\n"
            f"Coverage: {coverage}\\n",
            "evaluation_summary.txt"
        )

        print(
            f"Logged version {version}: "
            f"accuracy={accuracy:.2f}, coverage={coverage:.2f}"
        )

print("Both MLflow runs completed.")
