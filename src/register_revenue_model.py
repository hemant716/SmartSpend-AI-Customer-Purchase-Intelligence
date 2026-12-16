
import json
from pathlib import Path

import mlflow
import mlflow.sklearn
import mlflow.xgboost

from mlflow.tracking import MlflowClient


# =====================================================
# 1. PROJECT CONFIGURATION
# =====================================================

ROOT = Path(__file__).resolve().parents[1]

DEPLOYMENT_DIR = ROOT / "models" / "deployment"

mlflow.set_tracking_uri(
    f"sqlite:///{(ROOT / 'mlflow.db').as_posix()}"
)

client = MlflowClient()


# =====================================================
# 2. MODEL CONFIGURATION
# =====================================================

exports = {
    "repeat_purchase": {
        "registered_name": "SmartSpendAI_RepeatPurchase",
        "framework": "sklearn"
    },

    "customer_revenue": {
        "registered_name": "SmartSpendAI_CustomerRevenue",
        "framework": "xgboost"
    }
}


# =====================================================
# 3. CREATE DEPLOYMENT DIRECTORY
# =====================================================

DEPLOYMENT_DIR.mkdir(
    parents=True,
    exist_ok=True
)

metadata = {}


# =====================================================
# 4. EXPORT MODELS
# =====================================================

for folder, config in exports.items():

    registered_name = config["registered_name"]
    framework = config["framework"]

    print("\n====================================")
    print("Exporting:", registered_name)
    print("====================================")

    # Check registered model
    registered_model = client.get_registered_model(
        registered_name
    )

    # Check champion alias
    if "champion" not in registered_model.aliases:
        raise ValueError(
            f"Champion alias missing: {registered_name}"
        )

    model_uri = (
        f"models:/{registered_name}@champion"
    )

    # Output path must not already exist
    output_path = DEPLOYMENT_DIR / folder

    if output_path.exists():
        raise FileExistsError(
            f"Export directory already exists: {output_path}\n"
            "Back it up or rename it before exporting again."
        )

    # Load and save using correct flavor
    if framework == "sklearn":

        model = mlflow.sklearn.load_model(
            model_uri
        )

        mlflow.sklearn.save_model(
            sk_model=model,
            path=str(output_path),
            skops_trusted_types=[
                "numpy.dtype",
                "sklearn.tree._tree.Tree"
            ]
        )

    elif framework == "xgboost":

        model = mlflow.xgboost.load_model(
            model_uri
        )

        mlflow.xgboost.save_model(
            xgb_model=model,
            path=str(output_path)
        )

    else:
        raise ValueError(
            f"Unsupported framework: {framework}"
        )

    metadata[folder] = {
        "registered_model": registered_name,
        "source_uri": model_uri,
        "framework": framework,
        "export_path": str(
            output_path.relative_to(ROOT)
        )
    }

    print("Model exported successfully.")
    print("Location:", output_path)


# =====================================================
# 5. SAVE METADATA
# =====================================================

metadata_path = DEPLOYMENT_DIR / "metadata.json"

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

print("\n====================================")
print("ALL MODELS EXPORTED SUCCESSFULLY")
print("====================================")

print("Deployment directory:", DEPLOYMENT_DIR)
print("Metadata file:", metadata_path)
