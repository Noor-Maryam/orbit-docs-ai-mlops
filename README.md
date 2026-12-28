# Orbit Docs AI — MLOps & LLMOps

## Project Overview
Observable AI service built using FastAPI.
Demonstrates MLflow, model versioning, evaluation, release gates,
monitoring, drift detection, automated testing, CI/CD and rollback.

## Technology Stack
- Python
- FastAPI
- MLflow
- Pandas and NumPy
- Pytest
- GitHub Actions

## Project Structure
- app/: FastAPI application and model
- data/: 20-case golden dataset
- experiments/: MLflow experiment script
- evaluation/: Release gate
- monitoring/: Request logs and monitoring script
- tests/: Automated tests
- reports/: Evaluation, monitoring and rollback reports
- .github/workflows/: CI workflow

## Installation
```bash
git clone https://github.com/Noor-Maryam/orbit-docs-ai-mlops.git
cd orbit-docs-ai-mlops
pip install -r requirements.txt
```

## Run API
```bash
ORBIT_VERSION=1.1.0 uvicorn app.main:app --reload
```
Swagger UI: http://127.0.0.1:8000/docs
Health: http://127.0.0.1:8000/health

## MLflow Experiments
| Version | Accuracy | Coverage |
|---|---:|---:|
| 1.0.0 | 45% | 45% |
| 1.1.0 | 100% | 100% |

Both experiment runs logged parameters, metrics and dataset artifacts.

Run: `python experiments/run_experiments.py`

## Golden Dataset and Release Gate
- 20 fixed evaluation cases
- Minimum accuracy: 90%
- Minimum coverage: 90%
- Version 1.0.0: BLOCKED
- Version 1.1.0: APPROVED

## Monitoring and Drift
| Metric | Result |
|---|---:|
| Requests | 30 |
| Errors | 3 |
| Error rate | 10% |
| P95 latency | 5.9 ms |
| Error alert | Triggered |
| Input drift rate | 100% |
| Drift alert | Triggered |

Evidence: `monitoring/requests.jsonl` and `reports/monitoring_report.json`.

## Automated Tests
Command: `pytest -v`
Result: 7 tests passed.

## CI/CD
GitHub Actions workflow: `.github/workflows/ci.yml`
Runs automated tests on pushes and pull requests to main.

## Rollback
- Candidate 1.2.0: BLOCKED
- Approved version 1.1.0: APPROVED
- Recovery: SUCCESSFUL
- Active version: 1.1.0

Evidence: `reports/rollback_report.json`.

## Reproducibility
Repository includes source code, requirements, golden dataset,
experiment script, evaluation reports, monitoring logs, tests and rollback evidence.

## Limitations
The AI response logic uses a lightweight rule-based mock model.
The project demonstrates MLOps workflows without paid model APIs or cloud infrastructure.


## Evidence

Evidence summaries generated from saved project reports and verified execution results are available in `reports/screenshots/`.

- Evaluation results
- Release gate results
- Monitoring and drift results
- Rollback and recovery results
- Pytest results
- MLflow experiment comparison
