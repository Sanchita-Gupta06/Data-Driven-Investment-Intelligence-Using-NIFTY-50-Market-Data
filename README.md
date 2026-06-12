# 📈 AI-Driven NIFTY Market Analytics & Portfolio Intelligence System

A comprehensive financial analytics platform that transforms historical Indian stock market data into actionable investment intelligence using Machine Learning, Deep Learning, Portfolio Optimization, and Quantitative Risk Analysis.

This project integrates market analytics, stock forecasting, portfolio construction, and risk evaluation into a unified investment intelligence platform focused on NIFTY-listed equities.

---

# Overview

The platform enables investors, analysts, and researchers to:

- Analyze historical stock market performance
- Explore sector-wise trends and market behavior
- Perform technical indicator analysis
- Forecast stock prices using LSTM networks
- Construct optimized investment portfolios
- Evaluate portfolio risk quantitatively
- Compare multiple investment strategies
- Visualize financial intelligence through an interactive dashboard

The system leverages historical NSE market data spanning multiple years and covers **47 actively traded NIFTY stocks** after preprocessing and data quality filtering.

---

# Key Functionalities

## Market Analytics
- Historical analysis of NIFTY-50 companies
- Sector-wise performance exploration
- Price trend visualization
- Volatility and return analysis

## Technical Analysis
Includes major trading indicators such as:
- RSI
- MACD
- Bollinger Bands
- Moving Averages

## Deep Learning Forecasting
- LSTM-based stock prediction model
- Sequential time-series forecasting
- Actual vs predicted trend visualization

## Portfolio Optimization
Three investment strategies:
- Conservative
- Balanced
- Aggressive

Features:
- Weight allocation
- Return simulation
- Portfolio comparison

## Financial Risk Modeling
Risk evaluation using:
- Sharpe Ratio
- Value at Risk (VaR)
- Maximum Drawdown
- Volatility Metrics

## Explainable Investment Signals
- BUY recommendations
- SELL indications
- HOLD suggestions
- Feature-based interpretation system

---

# Technology Stack

| Category | Technologies |
|-----------|-------------|
| Programming Language | Python 3.12 |
| Deep Learning | TensorFlow, Keras |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas, NumPy |
| Statistical Analysis | Statsmodels |
| Optimization | SciPy |
| Technical Indicators | TA-Lib |
| Visualization | Plotly, Matplotlib, Seaborn |
| Dashboard | Streamlit |

---

# nstallation & Setup

## Clone Repository

```bash
git clone https://github.com/Sanchita-Gupta06/Data-Driven-Investment-Intelligence-Using-NIFTY-50-Market-Data.git

cd nifty50-investment-platform
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / macOS

```bash
python -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Dataset Setup

Download datasets from Kaggle:

### Primary Dataset

https://www.kaggle.com/datasets/rohanrao/nifty50-stock-market-data/data

### Additional Dataset

https://www.kaggle.com/datasets/stoicstatic/india-stock-data-nse-1990-2020
---

# Notebook Execution Workflow

Launch Jupyter Notebook:

```bash
jupyter notebook
```

Run notebooks sequentially:

| Step | Notebook | Objective |
|--------|----------|----------|
| 1 | 01_EDA.ipynb | Exploratory Data Analysis |
| 2 | 02_feature_engineering.ipynb | Technical Feature Engineering |
| 3 | 03_stock_predictor.ipynb | LSTM Training & Forecasting |
| 4 | 04_portfolio.ipynb | Portfolio Optimization |
| 5 | 05_risk_assessment.ipynb | Risk Analytics |

---

# Running the Dashboard

Start Streamlit:

```bash
python -m streamlit run app/dashboard.py 
```

Open in browser:

```text
http://localhost:8501
```

---

# Predictive Model Performance

## HDFCBANK Forecasting Results

| Metric | Value |
|----------|----------|
| RMSE | ₹202.25 |
| MAE | ₹159.43 |
| R² Score | 0.7418 |
| Directional Accuracy | 51.54% |

---

## Model Comparison

| Model | RMSE | R² Score |
|---------|---------|---------|
| Linear Regression | ₹67.83 | 0.9731 |
| Random Forest | ₹164.64 | 0.8417 |
| LSTM Network | ₹202.25 | 0.7418 |

---

# Portfolio Optimization Results

## Strategy Comparison

| Strategy | Expected Annual Return | Annual Risk | Sharpe Ratio |
|-----------|----------------------|------------|--------------|
| Conservative | 20.2% | 15.6% | 0.91 |
| Balanced | 28.3% | 19.3% | 1.15 |
| Aggressive | 33.8% | 26.6% | 1.05 |

---

## Major Holdings in Optimized Portfolio

| Stock | Allocation |
|----------|----------|
| BAJAJFINSV | 19.46% |
| BRITANNIA | 18.91% |
| SHREECEM | 12.48% |
| HINDUNILVR | 10.71% |
| BAJFINANCE | 8.34% |
| TITAN | 5.86% |
| DRREDDY | 5.35% |
| ADANIPORTS | 4.94% |
| TCS | 2.95% |

The **Balanced Portfolio** emerged as the most efficient allocation, delivering the highest risk-adjusted return among all tested strategies.
---

# Future Enhancements

- Transformer-Based Stock Forecasting
- Reinforcement Learning Portfolio Allocation
- Real-Time NSE Data Integration
- News Sentiment Analysis
- Explainable AI for Investment Decisions
- Automated Portfolio Rebalancing
- Multi-Asset Portfolio Support

---

# Project Team

<div align="center">

| Team Member | Enrollment ID |
|------------|---------------|
| **Sanchita Gupta** | `23119040` |
| **Harsh Gupta** | `23113062` |

</div>

---

