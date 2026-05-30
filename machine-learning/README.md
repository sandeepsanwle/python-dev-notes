# 🤖 Machine Learning

> Teach computers to learn patterns from data.

## 🎯 Overview

Machine Learning builds models that learn from data to make predictions or decisions. Python's scikit-learn is the standard toolkit for classical ML.

## 🗺️ Roadmap

```mermaid
flowchart TD
    A[Python + Data Science] --> B[ML Concepts]
    B --> C[scikit-learn]
    C --> D[Regression]
    D --> E[Classification]
    E --> F[Clustering]
    F --> G[Model Evaluation]
    G --> H[Feature Selection]
    H --> I[Cross Validation & Pipelines]
    I --> J[Deployment]
```

## 🪜 Beginner → Advanced Guide

| Level | Focus |
| --- | --- |
| Beginner | Supervised vs unsupervised, train/test split, simple models |
| Intermediate | Regression, classification, evaluation metrics, CV |
| Advanced | Feature selection, pipelines, hyperparameter tuning, deployment |

## 🧠 Required Skills

- Python, NumPy, Pandas
- Statistics & linear algebra basics
- scikit-learn
- Model evaluation & validation

## 📚 Topic Notes

### Scikit-learn
The core ML library: consistent `fit`/`predict`/`transform` API, datasets, preprocessing, models, metrics, pipelines.

```python
from sklearn.linear_model import LinearRegression
model = LinearRegression().fit(X_train, y_train)
preds = model.predict(X_test)
```

### Regression
Predict continuous values (price, temperature). Linear, Ridge, Lasso, decision-tree, and gradient-boosting regressors. Metrics: MAE, MSE, RMSE, R².

### Classification
Predict categories (spam/not spam). Logistic regression, SVM, random forests, gradient boosting. Metrics: accuracy, precision, recall, F1, ROC-AUC.

### Clustering
Unsupervised grouping (customer segments). K-Means, DBSCAN, hierarchical. Evaluate with silhouette score.

### Model Evaluation
Choose metrics matching the problem. Watch for imbalanced data — accuracy can mislead; use precision/recall/F1, confusion matrix.

### Feature Selection
Remove irrelevant/redundant features: filter (correlation), wrapper (RFE), embedded (Lasso, tree importances) methods.

### Cross Validation
Estimate generalization robustly with k-fold CV instead of a single train/test split. Prevents overfitting to one split.

### Pipelines
Chain preprocessing + model into one object (`Pipeline`) to prevent data leakage and simplify deployment. Combine with `GridSearchCV`.

## 🛠️ Recommended Projects

- House price prediction (regression)
- Spam / churn classifier
- Customer segmentation (clustering)
- End-to-end ML pipeline + API serving

## 🎤 Interview Topics

- Bias-variance tradeoff; overfitting vs underfitting
- Supervised vs unsupervised learning
- Evaluation metrics & when to use each
- Regularization (L1/L2), cross-validation
- Handling imbalanced data & feature scaling

➡️ See [machine-learning-interview.md](../07-interview-preparation/machine-learning-interview.md)

## 📦 Best Libraries

`scikit-learn`, `numpy`, `pandas`, `xgboost`, `lightgbm`, `imbalanced-learn`, `joblib`, `optuna`, `mlflow`.

## ✅ Best Practices

- Always split data and validate with CV.
- Use pipelines to avoid data leakage.
- Scale features for distance/gradient-based models.
- Start simple (baseline) before complex models.
- Track experiments (MLflow) and version data/models.

---

[⬅️ Back to main README](../README.md)
