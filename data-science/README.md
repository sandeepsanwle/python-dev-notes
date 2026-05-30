# 📊 Data Science

> Turn raw data into insights and decisions.

## 🎯 Overview

Data Science combines statistics, programming, and domain knowledge to extract insights from data. Python is the dominant language, powered by NumPy, Pandas, and visualization libraries.

## 🗺️ Roadmap

```mermaid
flowchart TD
    A[Python + Stats] --> B[NumPy]
    B --> C[Pandas]
    C --> D[Data Cleaning]
    D --> E[EDA & Visualization]
    E --> F[Feature Engineering]
    F --> G[Statistics & Probability]
    G --> H[Communicate Insights]
```

## 🪜 Beginner → Advanced Guide

| Level | Focus |
| --- | --- |
| Beginner | NumPy arrays, Pandas DataFrames, basic plots |
| Intermediate | Data cleaning, EDA, grouping, joins, visualization |
| Advanced | Feature engineering, statistical testing, storytelling |

## 🧠 Required Skills

- Python, NumPy, Pandas
- Statistics & probability
- Data visualization
- SQL for data access
- Critical thinking & communication

## 📚 Topic Notes

### NumPy
Foundation for numerical computing: n-dimensional arrays (`ndarray`), vectorized operations, broadcasting. Much faster than Python lists for math.

```python
import numpy as np
a = np.array([1, 2, 3])
print(a * 2)          # [2 4 6] (vectorized)
print(a.mean())       # 2.0
```

### Pandas
Tabular data with `Series` and `DataFrame`. Read/write CSV/Excel/SQL, filter, group, join, pivot.

```python
import pandas as pd
df = pd.read_csv("data.csv")
df[df["age"] > 30].groupby("city")["salary"].mean()
```

### Matplotlib
Low-level plotting library — line, bar, scatter, histograms. Full control over figures.

### Seaborn
High-level statistical visualization built on Matplotlib — beautiful defaults, `heatmap`, `pairplot`, `boxplot`.

### Data Cleaning
Handle missing values (`fillna`/`dropna`), duplicates, types, outliers, and inconsistent formats. ~80% of DS work.

### EDA (Exploratory Data Analysis)
Summarize and visualize to understand distributions, correlations, and patterns before modeling (`df.describe()`, `df.corr()`).

### Feature Engineering
Create/transform features: encoding categoricals, scaling, binning, datetime features, interaction terms.

### Statistics
Descriptive (mean, median, std) and inferential (hypothesis tests, confidence intervals, p-values).

### Probability
Distributions, Bayes' theorem, expected value — the math behind ML and inference.

### Data Visualization
Communicate findings clearly: pick the right chart, label axes, avoid misleading scales.

## 🛠️ Recommended Projects

- Exploratory analysis of a public dataset (Titanic, housing)
- Sales dashboard with Pandas + Plotly
- A/B test analysis
- Data cleaning pipeline for messy CSVs

## 🎤 Interview Topics

- Pandas operations (groupby, merge, pivot)
- NumPy broadcasting & vectorization
- Handling missing data & outliers
- Statistics: distributions, hypothesis testing, p-values
- Bias/variance, correlation vs causation

➡️ See [machine-learning-interview.md](../07-interview-preparation/machine-learning-interview.md)

## 📦 Best Libraries

`numpy`, `pandas`, `matplotlib`, `seaborn`, `scipy`, `plotly`, `statsmodels`, `jupyter`, `polars`.

## ✅ Best Practices

- Use notebooks for exploration, scripts/modules for production.
- Vectorize with NumPy/Pandas instead of Python loops.
- Validate data assumptions; visualize before concluding.
- Document and version datasets and analyses.

---

[⬅️ Back to main README](../README.md)
