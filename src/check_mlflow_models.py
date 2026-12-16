
from pathlib import Path
import mlflow

from mlflow.tracking import MlflowClient

ROOT = Path(__file__).resolve().parents[1]

mlflow.set_tracking_uri(
    f"sqlite:///{(ROOT / 'mlflow.db').as_posix()}"
)

client = MlflowClient()

print("\n========== TRACKING URI ==========")
print(mlflow.get_tracking_uri())

print("\n========== EXPERIMENTS ==========")

experiments = client.search_experiments()

for experiment in experiments:

    print(
        "\nExperiment:",
        experiment.name,
        "| ID:",
        experiment.experiment_id
    )

    runs = client.search_runs(
        experiment_ids=[experiment.experiment_id],
        max_results=20
    )

    for run in runs:

        print("Run ID:", run.info.run_id)
        print("Status:", run.info.status)
        print("Artifacts URI:", run.info.artifact_uri)

        print("Logged parameters:", run.data.params)

print("\n========== REGISTERED MODELS ==========")

registered_models = client.search_registered_models()

if not registered_models:
    print("No registered models found.")

for model in registered_models:
    print("Model:", model.name)

print("\n========== CHECK COMPLETE ==========")
