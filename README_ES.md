# 💳 Análisis de Riesgo Crediticio — Predicción de Default y Credit Scoring

> **Pipeline end-to-end de riesgo crediticio que puntúa 117K+ solicitantes de préstamos, predice la probabilidad de default con AUC-ROC 0.8428, y genera un scorecard de crédito estilo FICO — entregando $6.6M de beneficio neto proyectado a través de decisiones de crédito basadas en datos.**

[![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)](https://python.org)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1.4-orange?logo=scikitlearn)](https://scikit-learn.org)
[![XGBoost](https://img.shields.io/badge/XGBoost-2.0-red?logo=xgboost)](https://xgboost.ai)
[![MySQL](https://img.shields.io/badge/MySQL-8.0-orange?logo=mysql)](https://mysql.com)
[![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow?logo=powerbi)](https://powerbi.microsoft.com)
[![Estado](https://img.shields.io/badge/Estado-Completo-brightgreen)]()

---

## 🧠 El Problema de Negocio

Un banco o fintech necesita decidir en segundos si aprobar o rechazar una solicitud de préstamo. El desafío no es binario — es probabilístico. Cada decisión tiene un costo:

- **Aprobar un préstamo malo** → pérdida por default (promedio 60% del monto)
- **Rechazar un buen solicitante** → revenue perdido y relación dañada
- **Sin sistema de scoring** → decisiones basadas en intuición, no en datos

Sin un modelo de riesgo crediticio:
- **Solicitantes de alto riesgo son aprobados** — generando pérdidas evitables
- **Buenos solicitantes son rechazados** — dejando revenue sobre la mesa
- **El riesgo del portfolio es invisible** — sin sistema de alerta temprana
- **La revisión manual es lenta e inconsistente** — las decisiones varían por analista

**Este proyecto construye un sistema automatizado de credit scoring desde cero.**

---

## ✅ La Solución

Un pipeline completo de riesgo crediticio que procesa 117K+ solicitantes reales, diseña indicadores financieros de riesgo, entrena y compara tres modelos de ML, genera un scorecard estilo FICO (300-850), optimiza el threshold de decisión para máximo valor de negocio, y clasifica a cada solicitante en niveles de riesgo accionables.

> *De datos brutos de solicitantes a un sistema de credit scoring listo para producción — capturando el 76.2% de los defaults y entregando $6.6M de beneficio neto proyectado.*

---

## 📐 Arquitectura

```
┌─────────────────────┐    ┌──────────────────────┐    ┌─────────────────────┐
│  Give Me Some Credit│───▶│  Pipeline ML Python  │───▶│     MySQL DB        │
│  (Dataset Kaggle)   │    │  EDA · Clean · Train │    │  4 tablas           │
│  117K+ solicitantes │    │  LR · RF · XGBoost   │    │  applicants         │
└─────────────────────┘    └──────────────────────┘    │  model_metrics      │
                                                        │  business_impact    │
                                                        │  tier_summary       │
                                                        └──────────┬──────────┘
                                                                   │
                                                    ┌──────────────▼──────────────┐
                                                    │      Dashboard Power BI      │
                                                    │  Monitor de Riesgo Crediticio│
                                                    └─────────────────────────────┘
```

---

## 🔄 Pipeline — Paso a Paso

| Paso | Acción | Tecnología | Valor de Negocio |
|------|--------|------------|------------------|
| 1 | EDA — patrones de default, edad, ingresos, utilización | Python · pandas · seaborn | Entender los drivers de riesgo por segmento |
| 2 | Limpieza — remoción de outliers, imputación de nulos | Python · pandas | Dataset confiable y listo para análisis |
| 3 | Feature engineering — indicadores financieros de riesgo | Python · pandas | Capturar lógica de negocio en variables para el modelo |
| 4 | SMOTE — manejar desbalance del 6.68% | imbalanced-learn | Entrenar modelos para detectar la clase minoritaria |
| 5 | Entrenar 3 modelos — LR, Random Forest, XGBoost | scikit-learn · xgboost | Comparar enfoques interpretables vs ensemble |
| 6 | Scorecard de crédito estilo FICO (300-850) | Python · scikit-learn | Output familiar y accionable para equipos de crédito |
| 7 | Clasificación en niveles de riesgo | Python · pandas | 5 niveles de Very Poor a Exceptional |
| 8 | Optimización de threshold para beneficio neto | Python · pandas | Punto de corte de aprobación basado en datos |
| 9 | Carga de solicitantes scored a base de datos | MySQL · SQLAlchemy | Modelo de datos escalable y consultable |

---

## 📊 Resultados Clave

| Métrica | Valor |
|---------|-------|
| Solicitantes totales scored | 117.411 |
| Tasa de default | 6,93% |
| Préstamos aprobados | 85.846 (73,1%) |
| Préstamos rechazados | 31.565 (26,9%) |
| Defaults capturados | **76,2% recall** |
| Pérdidas evitadas (proyectado) | **$55,8M** |
| Beneficio neto (proyectado) | **$6,6M** |
| Mejor AUC-ROC | **0,8428** (Random Forest) |
| Threshold óptimo | 0,42 |

---

## 🤖 Comparación de Modelos

| Modelo | AUC-ROC | Avg Precision | Recall | Precision | F1 |
|-------|---------|---------------|--------|-----------|-----|
| Logistic Regression | 0,7722 | 0,2233 | 61,1% | 17,1% | 0,27 |
| **Random Forest** ★ | **0,8428** | **0,3571** | **67,1%** | **23,9%** | **0,35** |
| XGBoost | 0,8389 | 0,3588 | 56,4% | 30,2% | 0,39 |

> Random Forest seleccionado como modelo de producción — mayor AUC-ROC (0,8428) y mejor recall para detección de defaults (67,1%). En riesgo crediticio, capturar más defaults (recall) se prioriza sobre la precisión — el costo de aprobar un préstamo malo supera el de rechazar uno bueno.

---

## 🎯 Scorecard de Crédito — Niveles de Riesgo

Todos los solicitantes puntuados en escala 300-850 y clasificados en 5 niveles:

| Nivel de Riesgo | Rango Score | Solicitantes | Tasa Default | Score Promedio | Decisión |
|-----------------|-------------|--------------|--------------|----------------|----------|
| Very Poor | 300-580 | 23.902 | **24,9%** | 482 | Rechazar |
| Fair | 580-670 | 19.449 | 5,9% | 628 | Revisar |
| Good | 670-740 | 18.149 | 2,8% | 707 | Aprobar |
| Very Good | 740-800 | 28.976 | 1,4% | 775 | Aprobar |
| Exceptional | 800-850 | 26.935 | **0,4%** | 817 | Fast-track |

> **Insight clave:** Los solicitantes Very Poor defaultean al 24,9% — 62x más que Exceptional (0,4%). El scorecard permite pricing basado en riesgo y reglas de decisión automatizadas.

---

## 💡 Feature Engineering

Más allá de los datos brutos del solicitante, se diseñaron los siguientes indicadores financieros de riesgo:

| Feature | Lógica | Señal de Riesgo |
|---------|--------|----------------|
| `TotalLatePayments` | Suma de todos los eventos de mora | 10x mayor en defaulters |
| `HighUtilization` | Utilización revolving > 75% | 5x mayor tasa de default |
| `DebtToIncome` | Ratio deuda × ingreso mensual | Métrica central de riesgo crediticio |
| `YoungBorrower` | Edad < 35 | 10,7% vs 6,3% tasa de default |
| `HasRealEstate` | Préstamos inmobiliarios > 0 | Indicador de estabilidad |
| `IncomePerDependent` | Ingreso / (dependientes + 1) | Índice de presión financiera |
| `MonthlyIncome_log` | Transformación log del ingreso | Reduce sesgo para ML |

---

## 🔍 Análisis en Detalle

**Análisis Exploratorio — Patrones de Default y Drivers de Riesgo**
![EDA Overview](img/eda_overview.png)
Distribución de default (6,68%), análisis de edad mostrando 18-35 como grupo de mayor riesgo (11,2%), patrones de utilización revolving, distribución de ingresos por estado de default, análisis de ratio de deuda, heatmap de pagos tardíos y tasa de default por grupo etario.

**Evaluación de Modelos — Curvas ROC, Matrices de Confusión e Importancia de Features**
![Model Evaluation](img/model_evaluation.png)
Curvas ROC para los tres modelos, matrices de confusión con desglose TP/FP/FN, top 12 features de Random Forest (RevolvingUtilization y TotalLatePayments dominan) y comparación de performance.

**Scorecard de Crédito e Impacto de Negocio**
![Scorecard Business Impact](img/scorecard_business_impact.png)
Distribución del score de crédito estilo FICO separando defaulters de no defaulters, tasa de default por nivel de riesgo, curva de beneficio neto identificando threshold óptimo en 0,42, y cascada de impacto de negocio.

**Resumen Ejecutivo — Resultados Dataset Completo**
![Executive Summary](img/executive_summary.png)
Tasa de default por nivel en 117K+ solicitantes, distribución de decisiones (73,1% aprobados), distribución del score completa con thresholds por nivel, comparación de modelos, impacto proyectado ($55,8M evitados → $6,6M neto) y tabla KPI.

---

## 📊 Dashboard
Power BI dashboard — coming soon. 
Full analysis and visualizations available in the notebook.

---

## 🛠️ Stack Tecnológico

| Capa | Tecnología | Propósito |
|------|------------|-----------|
| Análisis | Python · pandas · numpy | Limpieza, EDA, feature engineering |
| Machine Learning | scikit-learn · XGBoost | Entrenamiento, evaluación, credit scoring |
| Manejo de desbalance | imbalanced-learn · SMOTE | Sobremuestreo sintético de la clase default |
| Visualización | matplotlib · seaborn | Gráficos de análisis y evaluación |
| Base de datos | MySQL 8.0 · SQLAlchemy | Almacenamiento estructurado con tablas indexadas |
| ETL | Python · pymysql | Pipeline de carga automatizado |
| Dashboard | Power BI · DAX | Dashboard de monitoreo de riesgo crediticio |

---

## 📁 Estructura del Repositorio

```
credit-risk-analysis/
│
├── notebooks/
│   └── 01_credit_risk.ipynb          # Pipeline completo: EDA, limpieza, ML, scorecard
├── scripts/
│   └── load_to_mysql.py              # ETL: solicitantes scored → MySQL
├── dashboard/
│   └── credit_risk.pbix              # Dashboard Power BI
├── data/
│   └── cs-training.csv               # Dataset fuente (no incluido en git)
├── img/                              # Capturas de análisis y dashboard
├── .env.example                      # Plantilla de variables de entorno
├── .gitignore
├── requirements.txt
├── LICENSE
└── README.md                         # Versión en inglés
```

---

## 👤 Autor

**Andrés Navarro**
Analista de Datos · Machine Learning · Financial Analytics · Python · SQL

[![GitHub](https://img.shields.io/badge/GitHub-AndyNavarro77-black?logo=github)](https://github.com/AndyNavarro77)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Conectar-blue?logo=linkedin)](https://www.linkedin.com/in/andr%C3%A9s-navarro77/)
[![Portfolio](https://img.shields.io/badge/Portfolio-Visitar-orange?logo=netlify)](https://andres-navarro-portfolio.netlify.app/)

---

*Desarrollado para demostrar capacidades de riesgo crediticio a nivel producción — feature engineering financiero, comparación multi-modelo, credit scoring estilo FICO y optimización de threshold orientada al negocio — habilidades directamente aplicables a banca, fintech, plataformas de lending y cualquier entorno de crédito orientado a datos.*