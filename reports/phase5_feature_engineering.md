# SmartSpend AI – Customer Feature Engineering Report

## 1. Objective

Convert historical retail transactions into customer-level features to support repeat purchase prediction, future revenue prediction, and customer segmentation.

## 2. Feature Engineering Strategy

- Observation window: 6 months
- Prediction window: 90 days
- Snapshot frequency: Monthly
- Customer identification: Customer ID

## 3. Generated Features

### RFM Features
- Recency
- Frequency
- Monetary

### Purchase Behaviour Features
- Total Quantity
- Average Unit Price
- Average Order Value
- Total Products
- Active Purchase Days
- Average Purchase Interval
- Purchase Interval Standard Deviation
- Recent 30-Day Revenue
- Recent 90-Day Revenue

## 4. Machine Learning Targets

### Classification
Target: Repeat_Purchase_90D

- 1 = Customer purchases within the next 90 days
- 0 = Customer does not purchase within the next 90 days

### Regression
Target: Future_Revenue_90D

Predict the customer's revenue during the next 90 days.

## 5. Dataset Statistics

- Number of customer snapshots:
- Number of unique customers:
- Number of features:
- Number of positive repeat purchase targets:
- Number of negative repeat purchase targets:
- Average future revenue:
- Median future revenue:

## 6. Data Leakage Prevention

Historical features were calculated using transactions before each snapshot date.

Future transactions were used exclusively to create target variables.

Customer ID and Snapshot Date were retained for tracking and temporal validation, not as initial predictive features.

## 7. Output Files

- customer_ml_dataset.csv
- customer_segmentation_features.csv
- customer_feature_snapshots.csv

## 8. Conclusion

Customer-level historical features and 90-day future targets were generated for the SmartSpend AI machine learning pipeline. The resulting datasets are prepared for temporal model validation, classification, regression, and customer segmentation.