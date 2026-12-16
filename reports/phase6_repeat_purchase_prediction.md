# SmartSpend AI – Repeat Purchase Prediction Report

## 1. Business Objective

Predict whether an existing customer will make at least one purchase within the next 90 days.

## 2. Dataset

- Input dataset: customer_ml_dataset.csv
- Observation window: 6 months
- Prediction window: 90 days
- Target: Repeat_Purchase_90D
- Feature count:

## 3. Data Splitting

- Training period:
- Validation period:
- Test period:
- Splitting strategy: Chronological

## 4. Models Implemented

- Logistic Regression
- Random Forest
- XGBoost

## 5. Validation Model Comparison

Record the actual validation results:

| Model | Precision | Recall | F1 | ROC-AUC | PR-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | | | | | |
| Random Forest | | | | | |
| XGBoost | | | | | |

## 6. Selected Model

- Selected model:
- Selection metric: PR-AUC
- Selected classification threshold:

## 7. Final Test Performance

- Accuracy:
- Precision:
- Recall:
- F1-score:
- ROC-AUC:
- PR-AUC:

## 8. Important Features

Record the top 10 features and their importance values.

## 9. Business Interpretation

Explain how the predictions can help a retail business:

- Identify potential repeat purchasers.
- Prioritize customer engagement campaigns.
- Allocate marketing budgets.
- Understand purchasing behaviour.
- Support customer retention strategies.

## 10. Limitations

- Historical purchasing behaviour may not capture all customer motivations.
- The model's performance can change over time.
- A predicted purchase is not a guaranteed purchase.
- Probability estimates may require calibration.
- Model evaluation depends on the quality of the historical dataset and target definition.

## 11. Conclusion

Three classification algorithms were implemented and evaluated using chronological validation. The selected model was assessed on a separate future-period test set and saved for reuse in the SmartSpend AI application.