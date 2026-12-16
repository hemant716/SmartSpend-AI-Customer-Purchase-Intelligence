
import joblib
import mlflow
import mlflow.sklearn

from pathlib import Path
from mlflow.tracking import MlflowClient


# =====================================================
# 1. PROJECT CONFIGURATION
# =====================================================

ROOT = Path(__file__).resolve().parents[1]

MODELS_DIR = ROOT / "models"
MLFLOW_DB = ROOT / "mlflow.db"

mlflow.set_tracking_uri(
    f"sqlite:///{MLFLOW_DB.as_posix()}"
)

client = MlflowClient()

# Create or select experiment
mlflow.set_experiment("SmartSpendAI_Deployment")


# =====================================================
# 2. EXISTING MODEL FILES
# =====================================================

models_to_register = {
    "repeat_purchase": {
        "path": MODELS_DIR / "repeat_purchase_model.pkl",
        "registered_name": "SmartSpendAI_RepeatPurchase"
    },

    "customer_revenue": {
        "path": MODELS_DIR / "customer_revenue_model.pkl",
        "registered_name": "SmartSpendAI_CustomerRevenue"
    }
}


# =====================================================
# 3. REGISTER MODELS
# =====================================================


# =====================================================
# 3. REGISTER MODELS
# =====================================================

for model_key, config in models_to_register.items():

    model_path = config["path"]
    registered_name = config["registered_name"]

    print("\n====================================")
    print("Processing:", registered_name)
    print("====================================")

    if not model_path.exists():
        raise FileNotFoundError(
            f"Model file not found: {model_path}"
        )

    model = joblib.load(model_path)

    print("Existing model loaded successfully.")

    with mlflow.start_run(
        run_name=f"{model_key}_registration"
    ) as run:

        mlflow.log_param(
            "model_type",
            model_key
        )

        mlflow.log_param(
            "source",
            "existing_trained_model"
        )

        mlflow.sklearn.log_model(
            sk_model=model,
            name="model",
            skops_trusted_types=[
                "numpy.dtype",
                "sklearn.tree._tree.Tree"
            ]
        )

        model_uri = f"runs:/{run.info.run_id}/model"

        print("Model logged successfully.")

    registered_version = mlflow.register_model(
        model_uri=model_uri,
        name=registered_name
    )

    client.set_registered_model_alias(
        name=registered_name,
        alias="champion",
        version=registered_version.version
    )

    print(
        "Registered version:",
        registered_version.version
    )

    print("Champion alias assigned successfully.")




# =====================================================
# 4. COMPLETION
# =====================================================

print("\n====================================")
print("MODEL REGISTRATION COMPLETED")
print("====================================")

print("Registered models:")

for model in client.search_registered_models():
    print(" -", model.name)

print("\nBoth existing models are registered.")
