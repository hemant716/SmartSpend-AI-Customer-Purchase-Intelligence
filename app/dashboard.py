
import os
import json
from pathlib import Path

import pandas as pd
import requests
import streamlit as st


# =====================================================
# 1. CONFIGURATION
# =====================================================

ROOT_DIR = Path(__file__).resolve().parents[1]

API_URL = os.getenv(
    "API_URL",
    "http://127.0.0.1:8000"
).rstrip("/")

DATA_PATH = (
    ROOT_DIR / "data" / "processed" /
    "customer_ml_dataset.csv"
)

REPEAT_CONFIG_PATH = (
    ROOT_DIR / "models" /
    "repeat_purchase_config.json"
)

REVENUE_CONFIG_PATH = (
    ROOT_DIR / "models" /
    "customer_revenue_config.json"
)


st.set_page_config(
    page_title="SmartSpend AI",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# 2. CUSTOM CSS
# =====================================================

st.markdown("""
<style>

/* Main application */

.stApp {
    background-color: #F5F7FB;
    color: #172033;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1500px;
}

/* Sidebar */

section[data-testid="stSidebar"] {
    background-color: #111827;
}

section[data-testid="stSidebar"] * {
    color: #F9FAFB;
}

section[data-testid="stSidebar"] .stSelectbox div {
    color: #172033;
}

/* Main headings */

h1 {
    color: #111827;
    font-weight: 800;
    letter-spacing: -1px;
}

h2, h3 {
    color: #1E293B;
    font-weight: 700;
}

/* Cards */

div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #E5EAF2;
    padding: 20px;
    border-radius: 14px;
    box-shadow: 0 3px 12px rgba(15, 23, 42, 0.04);
}

div[data-testid="stMetricLabel"] {
    color: #64748B;
    font-size: 14px;
    font-weight: 600;
}

div[data-testid="stMetricValue"] {
    color: #172033;
    font-weight: 800;
}

/* Buttons */

.stButton > button {
    background-color: #4F46E5;
    color: white;
    border: none;
    border-radius: 9px;
    padding: 10px 18px;
    font-weight: 600;
    transition: 0.2s;
}

.stButton > button:hover {
    background-color: #4338CA;
    color: white;
    border: none;
}

/* Inputs */

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {
    border-radius: 9px;
}

/* Tabs */

button[data-baseweb="tab"] {
    font-weight: 600;
}

/* Section divider */

hr {
    border-color: #E2E8F0;
}

/* Custom information cards */

.info-card {
    background: white;
    border: 1px solid #E5EAF2;
    border-radius: 14px;
    padding: 20px;
    margin-bottom: 12px;
}

.hero-card {
    background: linear-gradient(
        120deg,
        #312E81,
        #4F46E5
    );
    padding: 28px;
    border-radius: 16px;
    color: white;
    margin-bottom: 25px;
}

.hero-card h2 {
    color: white;
    margin-bottom: 5px;
}

.hero-card p {
    color: #E0E7FF;
    margin-bottom: 0;
}

.small-label {
    color: #64748B;
    font-size: 13px;
    font-weight: 600;
}

.result-card {
    background: white;
    border: 1px solid #E5EAF2;
    border-radius: 14px;
    padding: 22px;
    margin-top: 12px;
}

.success-text {
    color: #059669;
    font-weight: 700;
}

.warning-text {
    color: #D97706;
    font-weight: 700;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 3. DATA LOADING
# =====================================================

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)

    if "Snapshot_Date" in df.columns:
        df["Snapshot_Date"] = pd.to_datetime(
            df["Snapshot_Date"],
            errors="coerce"
        )

    return df


@st.cache_data
def load_config(path):
    with open(path, encoding="utf-8") as file:
        return json.load(file)




def make_json_safe(row):
    result = {}

    for key, value in row.items():

        if pd.isna(value):
            result[key] = None

        elif hasattr(value, "item"):
            result[key] = value.item()

        else:
            result[key] = value

    return result

def api_post(endpoint, payload):

    response = requests.post(
        f"{API_URL}{endpoint}",
        json=payload,
        timeout=60
    )

    response.raise_for_status()

    return response.json()


# =====================================================
# 4. LOAD PROJECT CONFIGURATION
# =====================================================

try:

    df = load_data()

    repeat_config = load_config(
        REPEAT_CONFIG_PATH
    )

    revenue_config = load_config(
        REVENUE_CONFIG_PATH
    )

    repeat_features = repeat_config["features"]
    revenue_features = revenue_config["features"]

except Exception as error:

    st.error(
        f"Unable to load project data: {error}"
    )

    st.stop()


if "Customer ID" not in df.columns:
    st.error("Customer ID column is missing.")
    st.stop()

if df.empty:
    st.error("The customer dataset is empty.")
    st.stop()



# =====================================================
# 5. SIDEBAR NAVIGATION
# =====================================================

st.sidebar.markdown(
    "# 🛍️ SmartSpend AI"
)

st.sidebar.caption(
    "Customer Intelligence Platform"
)

st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Customer Predictions",
        "Customer Segmentation",
        "Model Features"
    ]
)

st.sidebar.divider()

st.sidebar.markdown(
    "### ⚙️ System Information"
)

st.sidebar.caption(
    "ML-powered customer analytics"
)

st.sidebar.caption(
    f"Total records: {len(df):,}"
)

st.sidebar.caption(
    "Backend: FastAPI"
)

st.sidebar.caption(
    "Frontend: Streamlit"
)


# =====================================================
# 6. BACKEND HEALTH CHECK
# =====================================================

try:

    health = requests.get(
        f"{API_URL}/health",
        timeout=5
    )

    api_connected = health.ok

except requests.RequestException:

    api_connected = False


# =====================================================
# 7. HEADER
# =====================================================

st.markdown("""
<div class="hero-card">

    <h2>Customer Purchase Intelligence</h2>

    <p>
    AI-powered customer behaviour analysis,
    repeat purchase prediction and future
    revenue forecasting.
    </p>

</div>
""", unsafe_allow_html=True)


col1, col2 = st.columns([3, 1])

with col1:

    st.caption(
        "SMARTSPEND AI  /  CUSTOMER ANALYTICS"
    )

with col2:

    if api_connected:
        st.success("● API Connected")
    else:
        st.error("● API Disconnected")


if not api_connected:

    st.error(
        "Cannot connect to FastAPI. "
        "Start your backend before making predictions."
    )

    st.stop()


# =====================================================
# 8. CUSTOMER SELECTION
# =====================================================

st.sidebar.markdown("### 👤 Select Customer")

if "Snapshot_Date" in df.columns:
    df = df.sort_values(
        "Snapshot_Date",
        na_position="last"
    )

customer_options = df.index.tolist()

selected_index = st.sidebar.selectbox(
    "Customer Record",
    options=customer_options,
    format_func=lambda idx: (
        f"{df.loc[idx, 'Customer ID']} | "
        f"{df.loc[idx, 'Snapshot_Date'].strftime('%Y-%m-%d')}"
        if (
            "Snapshot_Date" in df.columns
            and pd.notna(df.loc[idx, "Snapshot_Date"])
        )
        else f"Customer {df.loc[idx, 'Customer ID']}"
    )
)

customer = df.loc[selected_index]

repeat_input = make_json_safe(
    customer[repeat_features]
)

revenue_input = make_json_safe(
    customer[revenue_features]
)


# =====================================================
# 9. CUSTOMER INFORMATION
# =====================================================

def show_customer_information():

    st.subheader("👤 Customer Overview")

    st.caption(
        "Selected customer profile and transaction snapshot."
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Customer ID",
            str(customer["Customer ID"])
        )

    with col2:

        snapshot = "Not Available"

        if (
            "Snapshot_Date" in df.columns
            and pd.notna(customer["Snapshot_Date"])
        ):
            snapshot = customer["Snapshot_Date"].strftime(
                "%d %b %Y"
            )

        st.metric(
            "Snapshot Date",
            snapshot
        )

    with col3:

        st.metric(
            "Dataset Records",
            f"{len(df):,}"
        )


# =====================================================
# 10. DASHBOARD PAGE
# =====================================================

if page == "Dashboard":

    show_customer_information()

    st.divider()

    st.subheader("📊 Customer Behaviour Overview")

    metric_columns = st.columns(3)

    metric_data = [
        ("Recency", "Recency", "days"),
        ("Frequency", "Frequency", "orders"),
        ("Monetary", "Monetary", "")
    ]

    for column, (label, key, suffix) in zip(
        metric_columns,
        metric_data
    ):

        with column:

            if key in df.columns:

                value = customer[key]

                if pd.notna(value):

                    st.metric(
                        label,
                        f"{value:,.2f} {suffix}".strip()
                    )

                else:

                    st.metric(label, "N/A")

            else:

                st.metric(label, "N/A")

    st.divider()

    st.subheader("🧠 AI Prediction Services")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="info-card">

            <h3>🔁 Repeat Purchase</h3>

            <p>
            Estimate the probability that a customer
            will make another purchase.
            </p>

        </div>
        """, unsafe_allow_html=True)

        if st.button(
            "Run Purchase Prediction",
            key="dashboard_repeat",
            use_container_width=True
        ):

            with st.spinner("Analyzing customer behaviour..."):

                try:

                    result = api_post(
                        "/predict/repeat-purchase",
                        {"features": repeat_input}
                    )

                    st.session_state["repeat_result"] = result

                except requests.RequestException as error:

                    st.error(f"Prediction failed: {error}")

    with col2:

        st.markdown("""
        <div class="info-card">

            <h3>💰 Revenue Forecasting</h3>

            <p>
            Predict the customer's expected
            revenue over the next 90 days.
            </p>

        </div>
        """, unsafe_allow_html=True)

        if st.button(
            "Run Revenue Prediction",
            key="dashboard_revenue",
            use_container_width=True
        ):

            with st.spinner("Forecasting future revenue..."):

                try:

                    result = api_post(
                        "/predict/revenue",
                        {"features": revenue_input}
                    )

                    st.session_state["revenue_result"] = result

                except requests.RequestException as error:

                    st.error(f"Prediction failed: {error}")

    # Display previously generated results

    if "repeat_result" in st.session_state:

        result = st.session_state["repeat_result"]

        st.markdown("#### Repeat Purchase Result")

        st.metric(
            "Purchase Probability",
            f"{result['purchase_probability']:.2%}"
        )

        st.write(
            "Decision:",
            result["decision"]
        )

    if "revenue_result" in st.session_state:

        result = st.session_state["revenue_result"]

        st.markdown("#### Revenue Forecast Result")

        st.metric(
            "Predicted Revenue (90 Days)",
            f"£{result['predicted_revenue_90d']:,.2f}"
        )


# =====================================================
# 11. CUSTOMER PREDICTIONS PAGE
# =====================================================

elif page == "Customer Predictions":

    show_customer_information()

    st.divider()

    st.title("🔮 AI Customer Predictions")

    tab1, tab2 = st.tabs([
        "🔁 Repeat Purchase",
        "💰 Revenue Prediction"
    ])

    with tab1:

        st.subheader("Repeat Purchase Prediction")

        st.write(
            "Analyze customer features to estimate "
            "the likelihood of a repeat purchase."
        )

        if st.button(
            "Predict Repeat Purchase",
            key="predict_repeat",
            use_container_width=True
        ):

            with st.spinner("Running ML model..."):

                try:

                    result = api_post(
                        "/predict/repeat-purchase",
                        {"features": repeat_input}
                    )

                    st.session_state["repeat_result"] = result

                except requests.RequestException as error:

                    st.error(f"Prediction failed: {error}")

        if "repeat_result" in st.session_state:

            result = st.session_state["repeat_result"]

            probability = result["purchase_probability"]

            st.markdown(
                '<div class="result-card">',
                unsafe_allow_html=True
            )

            st.metric(
                "Purchase Probability",
                f"{probability:.2%}"
            )

            st.progress(
                max(0.0, min(1.0, float(probability)))
            )

            st.subheader(
                f"Decision: {result['decision']}"
            )

            st.write(
                f"Classification Threshold: "
                f"{result['threshold']}"
            )

            st.markdown("</div>", unsafe_allow_html=True)

    with tab2:

        st.subheader("90-Day Revenue Forecast")

        st.write(
            "Estimate the future revenue contribution "
            "of the selected customer."
        )

        if st.button(
            "Predict Future Revenue",
            key="predict_revenue",
            use_container_width=True
        ):

            with st.spinner("Calculating revenue forecast..."):

                try:

                    result = api_post(
                        "/predict/revenue",
                        {"features": revenue_input}
                    )

                    st.session_state["revenue_result"] = result

                except requests.RequestException as error:

                    st.error(f"Prediction failed: {error}")

        if "revenue_result" in st.session_state:

            result = st.session_state["revenue_result"]

            st.metric(
                "Predicted Revenue (90 Days)",
                f"£{result['predicted_revenue_90d']:,.2f}"
            )


# =====================================================
# 12. CUSTOMER SEGMENTATION PAGE
# =====================================================

elif page == "Customer Segmentation":

    show_customer_information()

    st.divider()

    st.title("🎯 RFM Customer Segmentation")

    st.write(
        "Analyze customers using Recency, Frequency "
        "and Monetary values."
    )

    rfm_columns = [
        "Recency",
        "Frequency",
        "Monetary"
    ]

    if all(
        column in df.columns
        for column in rfm_columns
    ):

        rfm_values = {
            "recency": float(customer["Recency"]),
            "frequency": float(customer["Frequency"]),
            "monetary": float(customer["Monetary"])
        }

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Recency",
            f"{rfm_values['recency']:,.2f}"
        )

        col2.metric(
            "Frequency",
            f"{rfm_values['frequency']:,.2f}"
        )

        col3.metric(
            "Monetary",
            f"{rfm_values['monetary']:,.2f}"
        )

        if st.button(
            "Predict Customer Segment",
            use_container_width=True
        ):

            with st.spinner("Identifying customer segment..."):

                try:

                    result = api_post(
                        "/predict/segment",
                        rfm_values
                    )

                    st.session_state["segment_result"] = result

                except requests.RequestException as error:

                    st.error(f"Segmentation failed: {error}")

        if "segment_result" in st.session_state:

            result = st.session_state["segment_result"]

            st.success(
                f"Customer Cluster: {result['cluster']}"
            )

            st.json(result)

    else:

        st.warning(
            "Required RFM columns are missing from the dataset."
        )


# =====================================================
# 13. MODEL FEATURES PAGE
# =====================================================

elif page == "Model Features":

    show_customer_information()

    st.divider()

    st.title("⚙️ Model Input Features")

    st.write(
        "Inspect the features passed to the machine learning models."
    )

    tab1, tab2 = st.tabs([
        "Repeat Purchase Features",
        "Revenue Features"
    ])

    with tab1:

        st.subheader("Repeat Purchase Model Inputs")

        st.json(repeat_input)

        st.caption(
            f"Total features: {len(repeat_input)}"
        )

    with tab2:

        st.subheader("Revenue Model Inputs")

        st.json(revenue_input)

        st.caption(
            f"Total features: {len(revenue_input)}"
        )


# =====================================================
# 14. FOOTER
# =====================================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#64748B;">

        <b>SmartSpend AI</b>

        <br>

        Customer Purchase Intelligence & Revenue Prediction System

        <br>

        Powered by Streamlit, FastAPI and Machine Learning

    </div>
    """,
    unsafe_allow_html=True
)
