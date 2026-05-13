# 💳 Credit Risk Analysis — Loan Default Prediction & Credit Scoring

> **End-to-end credit risk pipeline that scores 117K+ loan applicants, predicts default probability with AUC-ROC 0.8428, and generates a FICO-style credit scorecard — delivering $6.6M in projected net benefit through data-driven loan decisions.**

[![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)](https://python.org)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1.4-orange?logo=scikitlearn)](https://scikit-learn.org)
[![XGBoost](https://img.shields.io/badge/XGBoost-2.0-red?logo=xgboost)](https://xgboost.ai)
[![MySQL](https://img.shields.io/badge/MySQL-8.0-orange?logo=mysql)](https://mysql.com)
[![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow?logo=powerbi)](https://powerbi.microsoft.com)
[![Status](https://img.shields.io/badge/Status-Complete-brightgreen)]()

---

## 🧠 The Business Problem

A bank or fintech needs to decide in seconds whether to approve or reject a loan application. The challenge isn't binary — it's probabilistic. Every decision carries a cost:

- **Approving a bad loan** → default loss (avg 60% of loan amount)
- **Rejecting a good loan** → lost revenue and damaged customer relationship
- **No scoring system** → decisions based on intuition, not data

Without a credit risk model:
- **High-risk applicants are approved** — generating avoidable losses
- **Good applicants are rejected** — leaving revenue on the table
- **Portfolio risk is invisible** — no early warning system for concentration risk
- **Manual review is slow and inconsistent** — decisions vary by analyst

**This project builds an automated credit scoring system from scratch.**

---

## ✅ The Solution

A complete credit risk pipeline that processes 117K+ real loan applicants, engineers financial risk indicators, trains and compares three ML models, generates a FICO-style credit scorecard (300-850), optimizes the decision threshold for maximum business value, and classifies every applicant into actionable risk tiers.

> *From raw applicant data to a production-ready credit scoring system — catching 76.2% of defaults and delivering $6.6M in projected net benefit.*

---

## 📐 Architecture Overview

```
┌─────────────────────┐    ┌──────────────────────┐    ┌─────────────────────┐
│  Give Me Some Credit│───▶│   Python ML Pipeline │───▶│     MySQL DB        │
│  (Kaggle Dataset)   │    │  EDA · Clean · Train │    │  4 structured tables│
│  117K+ applicants   │    │  LR · RF · XGBoost   │    │  applicants         │
└─────────────────────┘    └──────────────────────┘    │  model_metrics      │
                                                        │  business_impact    │
                                                        │  tier_summary       │
                                                        └──────────┬──────────┘
                                                                   │
                                                    ┌──────────────▼──────────────┐
                                                    │      Power BI Dashboard      │
                                                    │  Credit Risk Monitor         │
                                                    └─────────────────────────────┘
```

---

## 🔄 Pipeline — Step by Step

| Step | Action | Technology | Business Value |
|------|--------|------------|----------------|
| 1 | EDA — default patterns, age, income, utilization | Python · pandas · seaborn | Understand risk drivers across applicant segments |
| 2 | Data cleaning — outlier removal, missing value imputation | Python · pandas | Reliable, analysis-ready dataset |
| 3 | Feature engineering — financial risk indicators | Python · pandas | Capture business logic in model-ready variables |
| 4 | SMOTE — handle 6.68% class imbalance | imbalanced-learn | Train models to detect the minority default class |
| 5 | Train 3 models — LR, Random Forest, XGBoost | scikit-learn · xgboost | Compare interpretable vs ensemble approaches |
| 6 | FICO-style credit scorecard (300-850) | Python · scikit-learn | Familiar, actionable output for credit teams |
| 7 | Risk tier classification | Python · pandas | 5 tiers from Very Poor to Exceptional |
| 8 | Threshold optimization for net business benefit | Python · pandas | Data-driven loan approval cutoff |
| 9 | Load scored applicants to relational database | MySQL · SQLAlchemy | Scalable, query-ready data model |

---

## 📊 Key Results

| Metric | Value |
|--------|-------|
| Total applicants scored | 117,411 |
| Default rate | 6.93% |
| Approved loans | 85,846 (73.1%) |
| Rejected loans | 31,565 (26.9%) |
| Defaults caught | **76.2% recall** |
| Losses avoided (projected) | **$55.8M** |
| Net benefit (projected) | **$6.6M** |
| Best model AUC-ROC | **0.8428** (Random Forest) |
| Optimal threshold | 0.42 |

---

## 🤖 Model Comparison

| Model | AUC-ROC | Avg Precision | Recall | Precision | F1 |
|-------|---------|---------------|--------|-----------|-----|
| Logistic Regression | 0.7722 | 0.2233 | 61.1% | 17.1% | 0.27 |
| **Random Forest** ★ | **0.8428** | **0.3571** | **67.1%** | **23.9%** | **0.35** |
| XGBoost | 0.8389 | 0.3588 | 56.4% | 30.2% | 0.39 |

> Random Forest selected as production model — highest AUC-ROC (0.8428) and best recall for default detection (67.1%). In credit risk, catching more defaults (recall) is prioritized over precision — the cost of approving a bad loan outweighs the cost of rejecting a good one.

---

## 🎯 Credit Scorecard — Risk Tiers

All applicants scored on a 300-850 scale and classified into 5 risk tiers:

| Risk Tier | Score Range | Applicants | Default Rate | Avg Score | Decision |
|-----------|-------------|------------|--------------|-----------|----------|
| Very Poor | 300-580 | 23,902 | **24.9%** | 482 | Reject |
| Fair | 580-670 | 19,449 | 5.9% | 628 | Review |
| Good | 670-740 | 18,149 | 2.8% | 707 | Approve |
| Very Good | 740-800 | 28,976 | 1.4% | 775 | Approve |
| Exceptional | 800-850 | 26,935 | **0.4%** | 817 | Fast-track |

> **Key insight:** Very Poor applicants default at 24.9% — 62x higher than Exceptional (0.4%). The scorecard enables precise risk-based pricing and automated decision rules.

---

## 💡 Feature Engineering

Beyond raw applicant data, the following financial risk indicators were engineered:

| Feature | Logic | Risk Signal |
|---------|-------|-------------|
| `TotalLatePayments` | Sum of all past-due events | 10x higher in defaulters |
| `HighUtilization` | Revolving utilization > 75% | 5x higher default rate |
| `DebtToIncome` | Debt ratio × monthly income | Core credit risk metric |
| `YoungBorrower` | Age < 35 | 10.7% vs 6.3% default rate |
| `HasRealEstate` | Real estate loans > 0 | Stability indicator |
| `IncomePerDependent` | Income / (dependents + 1) | Financial pressure index |
| `MonthlyIncome_log` | Log transform of income | Reduces skew for ML |

---

## 🔍 Analysis Deep Dive

**Exploratory Data Analysis — Default Patterns & Risk Drivers**
![EDA Overview](img/eda_overview.png)
Default distribution (6.68%), age analysis showing 18-35 as highest risk group (11.2%), revolving utilization patterns, income distribution by default status, debt ratio analysis, late payment heatmap, and default rate by age group.

**Model Evaluation — ROC Curves, Confusion Matrices & Feature Importance**
![Model Evaluation](img/model_evaluation.png)
ROC curves for all three models, confusion matrices showing TP/FP/FN breakdown, Random Forest top 12 feature importances (RevolvingUtilization and TotalLatePayments dominate), and model performance comparison.

**Credit Scorecard & Business Impact**
![Scorecard Business Impact](img/scorecard_business_impact.png)
FICO-style credit score distribution separating defaulters from non-defaulters, default rate by risk tier, net business benefit curve identifying optimal threshold at 0.42, and business impact waterfall.

**Executive Summary — Full Dataset Results**
![Executive Summary](img/executive_summary.png)
Default rate by tier across 117K+ applicants, loan decision distribution (73.1% approved), full credit score distribution with tier thresholds, model comparison, projected business impact ($55.8M avoided → $6.6M net), and KPI summary table.

---

## 📊 Dashboard
Power BI dashboard — coming soon. 
Full analysis and visualizations available in the notebook.

---

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
|-------|------------|---------|
| Analysis | Python · pandas · numpy | Data cleaning, EDA, feature engineering |
| Machine Learning | scikit-learn · XGBoost | Model training, evaluation, credit scoring |
| Imbalance handling | imbalanced-learn · SMOTE | Synthetic oversampling of default class |
| Visualization | matplotlib · seaborn | Analysis charts and model evaluation plots |
| Database | MySQL 8.0 · SQLAlchemy | Structured storage with indexed tables |
| ETL | Python · pymysql | Automated data loading pipeline |
| Dashboard | Power BI · DAX | Credit risk monitoring dashboard |

---

## 📁 Repository Structure

```
credit-risk-analysis/
│
├── notebooks/
│   └── 01_credit_risk.ipynb          # Full pipeline: EDA, cleaning, ML, scorecard
├── scripts/
│   └── load_to_mysql.py              # ETL: scored applicants → MySQL
├── dashboard/
│   └── credit_risk.pbix              # Power BI dashboard
├── data/
│   └── cs-training.csv               # Source dataset (not tracked in git)
├── img/                              # Analysis and dashboard screenshots
├── .env.example                      # Environment variables template
├── .gitignore
├── requirements.txt
├── LICENSE
└── README_ES.md                      # Spanish version
```

---

## 👤 Author

**Andrés Navarro**
Data Analyst · Machine Learning · Financial Analytics · Python · SQL

[![GitHub](https://img.shields.io/badge/GitHub-AndyNavarro77-black?logo=github)](https://github.com/AndyNavarro77)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue?logo=linkedin)](https://www.linkedin.com/in/andr%C3%A9s-navarro77/)
[![Portfolio](https://img.shields.io/badge/Portfolio-Visit-orange?logo=netlify)](https://andres-navarro-portfolio.netlify.app/)

---

*Built to demonstrate production-grade credit risk capabilities — financial feature engineering, multi-model comparison, FICO-style credit scoring, and business-driven threshold optimization — skills directly applicable to banking, fintech, lending platforms, and any data-driven credit environment.*