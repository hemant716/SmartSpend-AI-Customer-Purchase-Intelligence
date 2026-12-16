
import numpy as np
import pandas as pd

from fastapi import FastAPI, HTTPException
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.model_loader import (
    repeat_model,
    revenue_model,
    repeat_features,
    revenue_features,
    repeat_threshold,
    revenue_target_transform,
    rfm_scaler,
    segmentation_model,
)

from app.schemas import CustomerFeatures, RFMInput


# =====================================================
# 1. FASTAPI APPLICATION
# =====================================================

app = FastAPI(
    title="SmartSpend AI API",
    description=(
        "Customer purchase intelligence, repeat purchase "
        "prediction, revenue forecasting and RFM segmentation."
    ),
    version="1.0.0",
)


# =====================================================
# 2. VALIDATION ERROR HANDLER
# =====================================================

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):
    return JSONResponse(
        status_code=422,
        content={
            "success": False,
            "error": "Request validation failed",
            "details": jsonable_encoder(exc.errors()),
            "message": "Check the JSON body, field names and data types.",
        },
    )


# =====================================================
# 3. CHECK MODEL AVAILABILITY
# =====================================================

def check_model(model, model_name):
    if model is None:
        raise HTTPException(
            status_code=503,
            detail=f"{model_name} model is not loaded.",
        )


# =====================================================
# 4. FEATURE VALIDATION
# =====================================================

def validate_features(input_features, expected_features):
    if not isinstance(input_features, dict):
        raise HTTPException(
            status_code=400,
            detail="The 'features' field must be a JSON object.",
        )

    expected_features = list(expected_features)

    if not expected_features:
        raise HTTPException(
            status_code=500,
            detail="The model's expected feature list is empty.",
        )

    missing = [
        feature
        for feature in expected_features
        if feature not in input_features
    ]

    extra = [
        feature
        for feature in input_features
        if feature not in expected_features
    ]

    if missing or extra:
        raise HTTPException(
            status_code=400,
            detail={
                "error": "Feature names do not match the model.",
                "missing_features": missing,
                "unexpected_features": extra,
                "expected_features": expected_features,
                "received_features": list(input_features.keys()),
                "message": (
                    "Send exactly the feature names returned "
                    "by the /model-info endpoint."
                ),
            },
        )

    row = {}

    for feature in expected_features:
        value = input_features[feature]

        if value is None:
            raise HTTPException(
                status_code=400,
                detail={
                    "error": "Null feature value",
                    "feature": feature,
                },
            )

        try:
            numeric_value = float(value)
        except (TypeError, ValueError):
            raise HTTPException(
                status_code=400,
                detail={
                    "error": "Invalid numeric feature",
                    "feature": feature,
                    "received_value": str(value),
                },
            )

        if not np.isfinite(numeric_value):
            raise HTTPException(
                status_code=400,
                detail={
                    "error": "Feature value must be finite",
                    "feature": feature,
                    "received_value": str(value),
                },
            )

        row[feature] = numeric_value

    # Keep exactly the same feature order used during training.
    return pd.DataFrame([row], columns=expected_features)


# =====================================================
# 5. HOME
# =====================================================

@app.get("/")
def home():
    return {
        "success": True,
        "message": "Welcome to SmartSpend AI API",
        "application": "SmartSpend AI",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": [
            "/health",
            "/model-info",
            "/predict/repeat-purchase",
            "/predict/revenue",
            "/predict/segment",
        ],
    }


# =====================================================
# 6. HEALTH CHECK
# =====================================================

@app.get("/health")
def health():
    return {
        "success": True,
        "status": "healthy",
        "application": "SmartSpend AI",
        "models": {
            "repeat_purchase": repeat_model is not None,
            "revenue": revenue_model is not None,
            "segmentation": segmentation_model is not None,
        },
    }


# =====================================================
# 7. MODEL FEATURE INFORMATION
# =====================================================

@app.get("/model-info")
def model_info():
    return {
        "success": True,
        "repeat_purchase": {
            "features": list(repeat_features),
            "threshold": float(repeat_threshold),
        },
        "revenue_prediction": {
            "features": list(revenue_features),
            "target_transform": revenue_target_transform,
        },
        "segmentation": {
            "features": [
                "Recency",
                "Frequency",
                "Monetary",
            ],
            "algorithm": "KMeans",
        },
    }


# =====================================================
# 8. REPEAT PURCHASE PREDICTION
# =====================================================
"""
@app.post("/predict/repeat-purchase")
def predict_repeat_purchase(data: CustomerFeatures):

    check_model(repeat_model, "Repeat purchase")

    try:
        X = validate_features(
            data.features,
            repeat_features,
        )

        probabilities = repeat_model.predict_proba(X)

        # Locate the probability corresponding to class 1.
        classes = list(repeat_model.classes_)

        if 1 not in classes:
            raise HTTPException(
                status_code=500,
                detail="Repeat purchase model does not contain class 1.",
            )

        positive_class_index = classes.index(1)

        probability = float(
            probabilities[0, positive_class_index]
        )

        prediction = int(probability >= repeat_threshold)

        decision = (
            "Likely to purchase"
            if prediction == 1
            else "Unlikely to purchase"
        )

        return {
            "success": True,
            "purchase_probability": probability,
            "prediction": prediction,
            "decision": decision,
            "threshold": float(repeat_threshold),
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail={
                "error": "Repeat purchase prediction failed",
                "message": str(error),
            },
        )
"""
@app.post("/predict/repeat-purchase")
def predict_repeat_purchase(data: CustomerFeatures):

    print("\n========== REPEAT PURCHASE DEBUG ==========")
    print("Received features:", data.features)
    print("Expected features:", repeat_features)
    print("===========================================\n")

    check_model(repeat_model, "Repeat purchase")

    try:
        X = validate_features(
            data.features,
            repeat_features,
        )

        probabilities = repeat_model.predict_proba(X)

        classes = list(repeat_model.classes_)

        if 1 not in classes:
            raise HTTPException(
                status_code=500,
                detail="Repeat purchase model does not contain class 1.",
            )

        positive_class_index = classes.index(1)

        probability = float(
            probabilities[0, positive_class_index]
        )

        prediction = int(probability >= repeat_threshold)

        decision = (
            "Likely to purchase"
            if prediction == 1
            else "Unlikely to purchase"
        )

        return {
            "success": True,
            "purchase_probability": probability,
            "prediction": prediction,
            "decision": decision,
            "threshold": float(repeat_threshold),
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail={
                "error": "Repeat purchase prediction failed",
                "message": str(error),
            },
        )
# =====================================================
# 9. REVENUE PREDICTION
# =====================================================

@app.post("/predict/revenue")
def predict_revenue(data: CustomerFeatures):

    check_model(revenue_model, "Revenue")

    try:
        X = validate_features(
            data.features,
            revenue_features,
        )

        prediction = float(
            revenue_model.predict(X)[0]
        )

        if revenue_target_transform == "log1p":
            prediction = float(np.expm1(prediction))

        if not np.isfinite(prediction):
            raise HTTPException(
                status_code=500,
                detail="Revenue model returned a non-finite prediction.",
            )

        prediction = max(prediction, 0.0)

        return {
            "success": True,
            "predicted_revenue_90d": prediction,
            "currency": "GBP",
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail={
                "error": "Revenue prediction failed",
                "message": str(error),
            },
        )


# =====================================================
# 10. RFM CUSTOMER SEGMENTATION
# =====================================================

@app.post("/predict/segment")
def predict_segment(data: RFMInput):

    check_model(segmentation_model, "Segmentation")

    if rfm_scaler is None:
        raise HTTPException(
            status_code=503,
            detail="RFM scaler is not loaded.",
        )

    try:
        rfm = pd.DataFrame(
            [{
                "Recency": data.recency,
                "Frequency": data.frequency,
                "Monetary": data.monetary,
            }]
        )

        rfm_values = rfm.to_numpy(dtype=float)

        if not np.isfinite(rfm_values).all():
            raise HTTPException(
                status_code=400,
                detail="RFM values must be finite numbers.",
            )

        if (rfm_values < 0).any():
            raise HTTPException(
                status_code=400,
                detail="RFM values cannot be negative.",
            )

        # Apply the same transformation used during training.
        rfm_log = np.log1p(rfm)

        rfm_scaled = rfm_scaler.transform(rfm_log)

        cluster = int(
            segmentation_model.predict(rfm_scaled)[0]
        )

        return {
            "success": True,
            "cluster": cluster,
            "recency": data.recency,
            "frequency": data.frequency,
            "monetary": data.monetary,
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail={
                "error": "Customer segmentation failed",
                "message": str(error),
            },
        )


# =====================================================
# 11. API INFORMATION
# =====================================================

@app.get("/api-info")
def api_info():
    return {
        "application": "SmartSpend AI",
        "description": "Customer Purchase Intelligence System",
        "version": "1.0.0",
        "framework": "FastAPI",
        "prediction_services": [
            "Repeat Purchase Prediction",
            "90-Day Revenue Prediction",
            "RFM Customer Segmentation",
        ],
    }
