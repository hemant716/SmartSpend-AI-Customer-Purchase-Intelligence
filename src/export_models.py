
import json
from pathlib import Path

import mlflow
import mlflow.sklearn

from mlflow.tracking import MlflowClient


# =====================================================
# 1. PROJECT CONFIGURATION
# =====================================================

ROOT = Path(__file__).resolve().parents[1]

MODELS_DIR = ROOT / "models"
DEPLOYMENT_DIR = MODELS_DIR / "deployment"

MLFLOW_DB = ROOT / "mlflow.db"

mlflow.set_tracking_uri(
    f"sqlite:///{MLFLOW_DB.as_posix()}"
)

client = MlflowClient()


# =====================================================
# 2. MODEL REGISTRY CONFIGURATION
# =====================================================

exports = {
    "repeat_purchase": "SmartSpendAI_RepeatPurchase",
    "customer_revenue": "SmartSpendAI_CustomerRevenue"
}


# =====================================================
# 3. CREATE DEPLOYMENT DIRECTORY
# =====================================================

DEPLOYMENT_DIR.mkdir(
    parents=True,
    exist_ok=True
)


# =====================================================
# 4. EXPORT REGISTERED MODELS
# =====================================================

metadata = {}

for folder, registered_name in exports.items():

    print(f"\nExporting: {registered_name}")

    # Check registered model
    try:
        registered_model = client.get_registered_model(
            registered_name
        )

    except Exception as error:
        raise RuntimeError(
            f"Registered model '{registered_name}' "
            "was not found in the current MLflow database. "
            "Check your model registration and tracking URI."
        ) from error

    # Check champion alias
    if "champion" not in registered_model.aliases:
        raise RuntimeError(
            f"Champion alias is missing for "
            f"'{registered_name}'. "
            "Assign the champion alias before exporting."
        )

    # Model URI
    model_uri = (
        f"models:/{registered_name}@champion"
    )

    # Load model
    model = mlflow.sklearn.load_model(
        model_uri
    )

    # Export location
    output_path = (
        DEPLOYMENT_DIR / folder
    )

    # Export model
    mlflow.sklearn.save_model(
        sk_model=model,
        path=str(output_path)
    )

    # Metadata
    metadata[folder] = {
        "registered_model": registered_name,
        "source_uri": model_uri,
        "export_path": str(
            output_path.relative_to(ROOT)
        )
    }

    print(f"Exported successfully: {output_path}")


# =====================================================
# 5. SAVE DEPLOYMENT METADATA
# =====================================================

metadata_path = (
    DEPLOYMENT_DIR / "metadata.json"
)

with open(
    metadata_path,
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        metadata,
        file,
        indent=4
    )


# =====================================================
# 6. COMPLETION
# =====================================================

print("\n===================================")
print("ALL MODELS EXPORTED SUCCESSFULLY")
print("===================================")

print("Deployment directory:", DEPLOYMENT_DIR)
print("Metadata:", metadata_path)

