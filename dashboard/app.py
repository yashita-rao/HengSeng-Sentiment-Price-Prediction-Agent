
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="Market Sentiment & Price Prediction",
    page_icon="📊",
    layout="wide"
)

st.title("Market Sentiment & Price Prediction Agent")
st.caption("Hong Kong and South Korea | Experimental research dashboard")

BASE_DIR = Path(__file__).resolve().parents[1]


summary_path = BASE_DIR / "reports" / "asset_summary.csv"
prediction_path = BASE_DIR / "reports" / "next_day_predictions.csv"

if summary_path.exists() and prediction_path.exists():
    summary = pd.read_csv(summary_path)
    predictions = pd.read_csv(prediction_path)
    demo_mode = False
else:
    from dashboard.demo_data import get_demo_data

    summary, predictions = get_demo_data()
    demo_mode = True

if demo_mode:
    st.info(
        "DEMO MODE: Synthetic demonstration data is being displayed. "
        "These are not real market prices or predictions."
    )
else:
    st.success("LOCAL REPORT MODE: Showing locally generated reports.")


st.warning(
    "Real social and news sentiment collection has not been performed. "
    "Predictions currently use price data only. Do not treat them as "
    "investment recommendations."
)

st.subheader("Market overview")

col1, col2, col3 = st.columns(3)

col1.metric("Assets monitored", len(summary))
col2.metric("Hong Kong assets", (summary["exchange"] == "Hong Kong").sum())
col3.metric("South Korea assets", (summary["exchange"] == "South Korea").sum())

st.divider()

st.subheader("Asset analysis")

exchange_filter = st.selectbox(
    "Select exchange",
    ["All", "Hong Kong", "South Korea"]
)

if exchange_filter == "All":
    filtered_summary = summary.copy()
else:
    filtered_summary = summary[
        summary["exchange"] == exchange_filter
    ].copy()

st.dataframe(
    filtered_summary,
    use_container_width=True,
    hide_index=True
)

st.divider()

st.subheader("Next-trading-session predictions")

prediction_filter = st.selectbox(
    "Filter predictions",
    ["All", "Up", "Down/Flat"]
)

if prediction_filter == "All":
    filtered_predictions = predictions.copy()
else:
    filtered_predictions = predictions[
        predictions["predicted_direction"] == prediction_filter
    ].copy()

filtered_predictions = filtered_predictions.sort_values(
    "probability_up",
    ascending=False
)

st.dataframe(
    filtered_predictions,
    use_container_width=True,
    hide_index=True
)

fig = px.bar(
    filtered_predictions,
    x="ticker",
    y="probability_up",
    color="predicted_direction",
    hover_data=["asset_name", "exchange"],
    title="Estimated probability of an upward move",
    labels={
        "ticker": "Asset",
        "probability_up": "Estimated probability",
        "predicted_direction": "Predicted direction"
    }
)

fig.update_layout(yaxis_tickformat=".0%")
st.plotly_chart(fig, use_container_width=True)

st.divider()

st.subheader("Support and resistance")

price_chart = px.bar(
    filtered_summary,
    x="ticker",
    y=["support_20d", "latest_price", "resistance_20d"],
    barmode="group",
    title="Latest price compared with 20-session range",
    labels={
        "value": "Price",
        "ticker": "Asset",
        "variable": "Price level"
    }
)

st.plotly_chart(price_chart, use_container_width=True)

st.divider()

st.subheader("Sentiment data status")

st.info(
    "Sentiment analysis modules are implemented, but real platform data "
    "has not been collected. Sentiment-based direction and position "
    "recommendations are therefore unavailable."
)

st.caption(
    "Data source: Yahoo Finance historical price data. "
    "Predictions: experimental Random Forest baseline. "
    "Support/resistance: recent 20-session high/low."
)
