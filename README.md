# SmartSpend AI – Customer Purchase Intelligence & Revenue Prediction System

An end-to-end Data Science and Machine Learning project that analyzes customer purchasing behavior, predicts repeat purchases, estimates future customer revenue, and segments customers to support data-driven business decisions.

---

## 1. Project Overview

**SmartSpend AI** is a customer intelligence platform designed to help e-commerce businesses understand customer behavior and make better marketing and revenue decisions.

The system uses historical transaction data to build machine learning models that identify potential repeat customers, estimate future customer revenue, and group customers based on purchasing behavior.

The project demonstrates an end-to-end Data Science workflow, including data preprocessing, SQL analysis, exploratory data analysis, feature engineering, machine learning, model explainability, experiment tracking, and application development.

## 2. Business Problem

E-commerce businesses generate large amounts of transaction data but often struggle to identify:

- Which customers are likely to purchase again?
- How much revenue will each customer generate in the next 90 days?
- Which customers are high-value, regular, or potentially at risk?
- How can customer behavior support better marketing decisions?

SmartSpend AI addresses these questions using data analytics and machine learning.

## 3. Project Objectives

1. Analyze historical customer purchasing behavior.
2. Clean and preprocess transaction data.
3. Perform SQL-based business analysis.
4. Identify important customer purchasing patterns.
5. Engineer customer-level features.
6. Predict repeat purchases within the next 90 days.
7. Predict customer revenue over the next 90 days.
8. Segment customers using RFM analysis and K-Means clustering.
9. Explain model predictions using SHAP.
10. Track machine learning experiments using MLflow.
11. Develop an interactive application for customer intelligence.

## 4. Dataset

**Dataset:** UCI Online Retail II

**Source:** https://archive.ics.uci.edu/dataset/502/online+retail+ii

The dataset contains historical online retail transactions from a UK-based non-store retailer.

### Important columns

| Column | Description |
|---|---|
| Invoice | Transaction invoice number |
| StockCode | Product identifier |
| Description | Product description |
| Quantity | Number of products purchased |
| InvoiceDate | Transaction date and time |
| Price | Unit price |
| Customer ID | Customer identifier |
| Country | Customer country |

**Note:** The dataset contains transaction-level records. Multiple product rows can belong to one invoice. Order counts should therefore use distinct invoice numbers where appropriate.

## 5. Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Database | PostgreSQL, SQL |
| Machine Learning | Scikit-learn, XGBoost (if implemented) |
| Customer Segmentation | RFM Analysis, K-Means |
| Model Explainability | SHAP |
| Experiment Tracking | MLflow |
| Backend | FastAPI |
| Frontend | Streamlit |
| Model Persistence | MLflow, Joblib (where used) |
| Deployment | Docker |
| Version Control | Git, GitHub |

## 6. Project Architecture

```text
Historical Transaction Data
          |
          v
Data Cleaning and Preprocessing
          |
          v
PostgreSQL Database
          |
          v
Exploratory Data Analysis
          |
          v
Customer Feature Engineering
          |
          v
Machine Learning Models
          |
          +-----------------------------+
          |              |              |
          v              v              v
    Repeat Purchase  Revenue        Customer
     Prediction     Prediction     Segmentation
          |              |              |
          +--------------+--------------+
                         |
                         v
                  SHAP Explainability
                         |
                         v
                  MLflow Tracking
                         |
                         v
                   Model Registry
                         |
                         v
                   FastAPI Backend
                         |
                         v
                  Streamlit Dashboard
                         |
                         v
                   Docker Deployment
```

## 7. Main Project Modules

### Module 1 – Data Understanding and Cleaning
- Load the UCI Online Retail II dataset.
- Understand the dataset structure and data types.
- Handle missing values.
- Remove invalid transactions according to defined cleaning rules.
- Handle duplicate records.
- Prepare clean transaction data.

### Module 2 – SQL and Database Engineering
- Store cleaned transaction data in PostgreSQL.
- Perform data-quality checks.
- Calculate business KPIs.
- Analyze monthly revenue.
- Identify top products and customers.
- Perform customer purchase-frequency analysis.

### Module 3 – Exploratory Data Analysis
- Analyze revenue trends.
- Understand customer purchasing behavior.
- Identify top-performing products.
- Analyze country-level sales.
- Study transaction patterns and seasonality.

### Module 4 – Customer Feature Engineering
Create customer-level features such as:

- Recency
- Frequency
- Monetary value
- Average order value
- Total quantity purchased
- Average purchase interval
- Customer lifetime purchase history

### Module 5 – Repeat Purchase Prediction

**Problem type:** Binary Classification

Predict whether a customer will make another purchase within the next 90 days.

**Target variable:** `will_purchase`

Models to evaluate:
- Logistic Regression
- Random Forest Classifier
- XGBoost Classifier (if implemented)

Evaluation metrics:
- Accuracy
- Precision
- Recall
- F1-score
- ROC-AUC

### Module 6 – Customer Revenue Prediction

**Problem type:** Regression

Estimate the revenue generated by each customer during the next 90 days.

**Target variable:** `revenue_90d`

Models to evaluate:
- Ridge Regression
- Random Forest Regressor
- XGBoost Regressor (if implemented)

Evaluation metrics:
- MAE
- RMSE
- R² Score

### Module 7 – Customer Segmentation

**Techniques:**
- RFM Analysis
- K-Means Clustering

Customer segments can include:
- High-value customers
- Loyal customers
- Regular customers
- New customers
- At-risk customers

Segment definitions should be based on the actual RFM analysis and clustering results.

### Module 8 – Model Explainability

Use SHAP (SHapley Additive exPlanations) to understand how different customer features influence model predictions.

Analysis may include:
- Global feature importance
- SHAP summary plots
- Individual customer explanations

### Module 9 – MLflow Experiment Tracking

Use MLflow to:
- Track machine learning experiments.
- Log model parameters.
- Record evaluation metrics.
- Save model artifacts.
- Compare model runs.
- Register selected model versions.

### Module 10 – Application Development and Deployment

**FastAPI**
- Build prediction endpoints.
- Validate incoming customer features.
- Load registered machine learning models.
- Return prediction results.

**Streamlit**
- Build an interactive customer intelligence dashboard.
- Display customer segments.
- Show repeat purchase predictions.
- Display predicted customer revenue.
- Present relevant visualizations.

**Docker**
- Containerize the application.
- Manage application dependencies.
- Support reproducible execution and deployment.

## 8. Project Folder Structure

```text
SmartSpend_AI/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── features/
│
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_sql_analysis.ipynb
│   ├── 04_eda.ipynb
│   ├── 05_feature_engineering.ipynb
│   ├── 06_repeat_purchase_prediction.ipynb
│   ├── 07_revenue_prediction.ipynb
│   ├── 08_customer_segmentation.ipynb
│   ├── 09_shap_explainability.ipynb
│   └── 10_mlflow_tracking.ipynb
│
├── src/
│   ├── classification/
│   ├── regression/
│   ├── segmentation/
│   ├── evaluation/
│   ├── mlflow_config.py
│   └── register_models.py
│
├── models/
├── reports/
│   └── mlflow/
│
├── app/
│   ├── main.py
│   └── dashboard.py
│
├── tests/
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .gitignore
└── README.md
```

*Adjust this structure to match your actual GitHub repository.*

## 9. Installation and Setup

### Step 1 – Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2 – Navigate to the project directory

```bash
cd SmartSpend_AI
```

### Step 3 – Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### Step 4 – Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5 – Configure PostgreSQL

Create a PostgreSQL database and configure your database connection using environment variables.

Example `.env` configuration:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=smartspend_db
DB_USER=your_username
DB_PASSWORD=your_password
```

Do not commit your `.env` file or database credentials to GitHub.

### Step 6 – Prepare the dataset

Download the UCI Online Retail II dataset and place the source file in:

```text
data/raw/
```

Run the data cleaning and feature engineering steps before training the models.

### Step 7 – Run MLflow

Configure the tracking URI as described in the project implementation.

For a local SQLite tracking setup:

```bash
mlflow ui --backend-store-uri sqlite:///mlflow.db --host 127.0.0.1 --port 5000
```

Open:

```text
http://127.0.0.1:5000
```

### Step 8 – Run the application

Use the actual entry points implemented in your repository.

Example:

```bash
uvicorn app.main:app --reload
```

For Streamlit:

```bash
streamlit run app/dashboard.py
```

## 10. Model Evaluation Results

Add your actual validation and final test results here after running the experiments.


### Classification – Repeat Purchase Prediction

| Model | Accuracy | Precision | Recall | F1-score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 0.6942 | 0.6939 | 0.5604 | 0.6201 | 0.7463 |
| Random Forest | **0.7173** | **0.7224** | 0.5929 | **0.6513** | **0.7702** |
| XGBoost | 0.7063 | 0.7071 | 0.5812 | 0.6380 | 0.7567 |

### Regression – Customer Revenue Prediction

| Model | MAE | RMSE | R² |
|---|---:|---:|---:|
| Linear Regression | 384.6774 | 1141.4365 | 0.7101 |
| Random Forest | 374.5812 | 1223.4879 | 0.6669 |
| XGBoost | 367.9554 | 1259.3570 | 0.6471 |
| XGBoost (Log Target) | **348.4846** | 1525.3512 | 0.4822 |
| Median Baseline | 459.5131 | 2169.0977 | -0.0470 |


### Classification Model Performance

Three machine learning algorithms were evaluated for predicting customer repeat purchases within the next 90 days: Logistic Regression, Random Forest, and XGBoost.

Random Forest achieved the strongest overall performance on the final test comparison, with an accuracy of 71.73%, precision of 72.24%, recall of 59.29%, F1-score of 65.13%, ROC-AUC of 77.02%, and PR-AUC of 76.08%.

Based on these results, Random Forest was selected as the preferred classification model among the evaluated algorithms.

The results indicate that the model can identify potential repeat purchasers with useful predictive performance. Further improvements may focus on increasing recall while maintaining acceptable precision.


## 11. Application Screenshots

Add screenshots of your implemented application here.

Suggested screenshots:

1. Project dashboard
2. Customer segmentation results
3. Repeat purchase prediction
4. Revenue prediction
5. Model evaluation dashboard
6. MLflow experiment comparison
7. SHAP explainability plots

Example:

```markdown
![SmartSpend Dashboard](reports/screenshots/dashboard.png)
```

## 12. Key Learning Outcomes

Through this project, the following practical skills can be demonstrated:

- End-to-end Data Science project development.
- Data cleaning and preprocessing.
- SQL and PostgreSQL database operations.
- Exploratory Data Analysis.
- Customer-level feature engineering.
- Classification and regression.
- Customer segmentation using RFM and K-Means.
- Model evaluation and explainability.
- MLflow experiment tracking and model management.
- REST API development using FastAPI.
- Interactive dashboard development using Streamlit.
- Containerization using Docker.

## 13. Limitations

- Predictions depend on the quality and historical coverage of the transaction dataset.
- Customer purchasing behavior may change over time.
- Revenue predictions are estimates, not guaranteed future revenue.
- Model performance must be validated on a separate chronological test period.
- The dataset may not represent every type of e-commerce business.

## 14. Future Enhancements

- Integrate real-time transaction data.
- Develop automated model retraining.
- Add customer retention campaign recommendations.
- Implement scheduled prediction pipelines.
- Monitor model drift and performance.
- Deploy the platform to a cloud environment.
- Add role-based access and production monitoring.

## 15. Author

**Name:** Hemant Vaidya



**Project:** SmartSpend AI – Customer Purchase Intelligence & Revenue Prediction System


---

## 16. License

This project is developed for educational and portfolio purposes. Add an appropriate open-source license if you intend to distribute the source code.

---

**SmartSpend AI – Turning Customer Transaction Data into Actionable Business Intelligence.**