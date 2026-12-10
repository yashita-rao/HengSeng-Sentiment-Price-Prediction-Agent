
# HengSeng Sentiment & Price Prediction Agent

An experimental Python-based market analysis application covering five Hong Kong stocks and five South Korean stocks.

## Project Overview

This project combines historical market data, social/news sentiment processing foundations, feature engineering, machine learning and an interactive Streamlit dashboard.

The current prototype generates next-trading-session price-direction predictions using historical price features.

**Important:** Real social-media and news collection has not yet been executed. Sentiment-related components have been implemented and tested using synthetic examples. Current predictions are price-only and are not investment recommendations.

## Assets Covered

### Hong Kong
- Tencent (0700.HK)
- Alibaba (9988.HK)
- HSBC (0005.HK)
- AIA (1299.HK)
- Meituan (3690.HK)

### South Korea
- Samsung Electronics (005930.KS)
- SK Hynix (000660.KS)
- NAVER (035420.KS)
- Kakao (035720.KS)
- Hyundai Motor (005380.KS)

## Technology Stack

- Python
- Pandas and NumPy
- Scikit-learn
- Yahoo Finance via yfinance
- Apify integration foundation
- Exa news-search integration foundation
- Streamlit
- Plotly
- Pytest

## Project Structure

```text
HengSeng_Project/
├── src/
│   ├── data/
│   ├── sentiment/
│   ├── features/
│   ├── models/
│   └── analysis/
├── dashboard/
│   └── app.py
├── tests/
├── data/
│   └── processed/
├── reports/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/yashita-rao/HengSeng-Sentiment-Price-Prediction-Agent.git
cd HengSeng-Sentiment-Price-Prediction-Agent
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Copy `.env.example` to `.env` and add your own credentials if authorized and required.

Never commit `.env` or expose API keys publicly.

## Running the Project

### Collect historical market prices

```bash
python -m src.data.price_collector
```

### Generate the ML dataset

```bash
python -m src.features.prepare_dataset
```

### Train the baseline model

```bash
python -m src.models.train_baseline
```

### Generate asset summaries

```bash
python -m src.analysis.asset_summary
```

### Generate next-session predictions

```bash
python -m src.models.next_day_predictor
```

### Launch the dashboard

```bash
python -m streamlit run dashboard/app.py
```

### Run automated tests

```bash
python -m pytest -v
```

## Current Implementation Status

| Component | Status |
|---|---|
| Historical market price collection | Implemented |
| Social data normalization | Implemented |
| Apify integration foundation | Implemented; Actor execution disabled |
| Exa integration foundation | Implemented; searches disabled |
| News normalization | Implemented |
| Sentiment scoring and aggregation | Implemented |
| Sentiment feature engineering | Implemented |
| Price feature engineering | Implemented |
| Random Forest baseline | Implemented |
| Baseline comparison | Implemented |
| Next-session prediction | Implemented |
| Asset summary | Implemented |
| Streamlit dashboard | Implemented |
| Real social/news data collection | Pending |
| Sentiment-enhanced model evaluation | Pending real data |

## Baseline Evaluation

The current chronological holdout evaluation produced:

| Model | Accuracy | Balanced Accuracy |
|---|---:|---:|
| Majority baseline | 42.3% | 50.0% |
| Momentum baseline | 51.5% | 51.2% |
| Random Forest | 47.7% | 51.8% |

These results indicate weak predictive performance. They do not establish a profitable trading strategy.

## Data and Limitations

- Historical market data is retrieved through Yahoo Finance and is not an official exchange feed.
- The current sentiment scorer uses English keyword matching and is not validated for Korean or Chinese-language content.
- Sentiment demonstrations use synthetic examples, not verified live posts or articles.
- Support and resistance are calculated from recent 20-session historical highs and lows.
- Prediction probabilities have not been calibrated.
- Market predictions are experimental and should not be used as financial advice.

## Security

- API credentials belong in the local `.env` file.
- `.env` is excluded through `.gitignore`.
- `.env.example` contains placeholders only.
- Apify Actor execution and Exa searches require explicit enablement and authorization.

## Testing

The current automated test suite contains 30 tests.

Latest result: **30 passed**.

## Future Improvements

1. Integrate approved social-media data sources.
2. Integrate Exa news results.
3. Improve multilingual sentiment analysis.
4. Validate sentiment data quality and timestamps.
5. Train and compare sentiment-enhanced prediction models.
6. Improve model evaluation and probability calibration.
7. Expand dashboard reporting and visualizations.
