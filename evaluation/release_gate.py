def check_release(metrics, minimum_accuracy=0.90, minimum_coverage=0.90):
    accuracy = metrics["accuracy"]
    coverage = metrics["coverage"]

    passed = (
        accuracy >= minimum_accuracy
        and coverage >= minimum_coverage
    )

    return {
        "release_approved": passed,
        "accuracy": accuracy,
        "coverage": coverage,
        "minimum_accuracy": minimum_accuracy,
        "minimum_coverage": minimum_coverage,
        "decision": "APPROVED" if passed else "BLOCKED"
    }
