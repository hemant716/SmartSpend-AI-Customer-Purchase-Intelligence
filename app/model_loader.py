
import json
import joblib

from pathlib import Path


# =====================================================
# 1. PROJECT PATHS
# =====================================================

ROOT_DIR = Path(__file__).resolve().parents[1]
MODELS_DIR = ROOT_DIR / "models"

#-----

# =====================================================
# 2. FILE VALIDATION
# =====================================================

def check_file(path):
    if not path.exists():
        raise FileNotFoundError(
            f"Required model file not found: {path}"
        )

    if not path.is_file():
        raise FileNotFoundError(
            f"Expected a file but found something else: {path}"
        )


# =====================================================
# 3. JSON CONFIGURATION LOADER
# =====================================================

def load_json(path):
    check_file(path)

    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


# =====================================================
# 4. LOAD MODEL CONFIGURATIONS
# =====================================================

repeat_config = load_json(
    MODELS_DIR / "repeat_purchase_config.json"
)

revenue_config = load_json(
    MODELS_DIR / "customer_revenue_config.json"
)


# =====================================================
# 5. LOAD TRAINED MODELS
# =====================================================

repeat_model_path = MODELS_DIR / "repeat_purchase_model.pkl"
revenue_model_path = MODELS_DIR / "customer_revenue_model.pkl"

check_file(repeat_model_path)
check_file(revenue_model_path)

repeat_model = joblib.load(repeat_model_path)
revenue_model = joblib.load(revenue_model_path)


# =====================================================
# 6. LOAD SEGMENTATION ARTIFACTS
# =====================================================

rfm_scaler_path = MODELS_DIR / "rfm_scaler.pkl"

segmentation_model_path = (
    MODELS_DIR / "customer_segmentation_kmeans.pkl"
)

check_file(rfm_scaler_path)
check_file(segmentation_model_path)

rfm_scaler = joblib.load(rfm_scaler_path)

segmentation_model = joblib.load(
    segmentation_model_path
)


# =====================================================
# 7. FEATURE CONFIGURATIONS
# =====================================================

repeat_features = repeat_config.get("features", [])
revenue_features = revenue_config.get("features", [])

if not repeat_features:
    raise ValueError(
        "No features found in repeat_purchase_config.json"
    )

if not revenue_features:
    raise ValueError(
        "No features found in customer_revenue_config.json"
    )


# =====================================================
# 8. INFERENCE CONFIGURATION
# =====================================================

repeat_threshold = float(
    repeat_config.get("classification_threshold", 0.5)
)

revenue_target_transform = revenue_config.get(
    "target_transform",
    "none"
)

if not 0 <= repeat_threshold <= 1:
    raise ValueError(
        "classification_threshold must be between 0 and 1."
    )


# =====================================================
# 9. LOAD STATUS
# =====================================================

print("SmartSpend AI models loaded successfully.")

print("Repeat purchase features:", repeat_features)
print("Revenue prediction features:", revenue_features)

print("Repeat purchase threshold:", repeat_threshold)
print("Revenue target transform:", revenue_target_transform)





