# 🤖 Machine Learning Interview Questions

> Common ML & Data Science interview questions with concise answers.

## 🟢 Fundamentals

1. **Supervised vs unsupervised learning?**
   Supervised learns from labeled data (regression/classification); unsupervised finds structure in unlabeled data (clustering, dimensionality reduction).

2. **What is the bias-variance tradeoff?**
   High bias → underfitting (too simple); high variance → overfitting (too complex). Goal: balance both for good generalization.

3. **Overfitting vs underfitting?**
   Overfitting: great on training, poor on test (memorizes noise). Underfitting: poor on both (too simple). Fix overfitting with regularization, more data, simpler models.

4. **What is cross-validation?**
   Splitting data into k folds to train/validate multiple times for a robust performance estimate, reducing dependence on one split.

5. **Train/validation/test split — why?**
   Train fits the model, validation tunes hyperparameters, test gives an unbiased final estimate.

## 🟡 Intermediate

6. **Precision vs recall vs F1?**
   Precision = TP/(TP+FP) (of predicted positives, how many correct). Recall = TP/(TP+FN) (of actual positives, how many caught). F1 = harmonic mean.

7. **When is accuracy misleading?**
   On imbalanced datasets — predicting the majority class yields high accuracy but poor minority detection. Use precision/recall/F1/ROC-AUC.

8. **L1 vs L2 regularization?**
   L1 (Lasso) drives some weights to zero (feature selection); L2 (Ridge) shrinks weights smoothly. Both reduce overfitting.

9. **What is feature scaling and when is it needed?**
   Normalizing features to comparable ranges; needed for distance/gradient-based models (KNN, SVM, neural nets), not tree-based ones.

10. **How do you handle missing data?**
    Drop rows/columns, impute (mean/median/mode/model-based), or use models that handle missingness. Choice depends on amount and pattern.

## 🔴 Advanced

11. **What is the curse of dimensionality?**
    As features grow, data becomes sparse and distances less meaningful, hurting many algorithms. Mitigate with feature selection/PCA.

12. **Bagging vs boosting?**
    Bagging trains models in parallel on bootstrapped samples (Random Forest) to reduce variance; boosting trains sequentially, correcting errors (XGBoost) to reduce bias.

13. **How do you prevent data leakage?**
    Fit preprocessing only on training data (use pipelines), avoid using future/target-derived features, and split before transforming.

14. **What is a confusion matrix?**
    A table of TP/FP/FN/TN used to compute precision, recall, accuracy, and F1.

15. **How do you choose a model?**
    Based on problem type, data size, interpretability, and validated performance — start simple (baseline), then iterate.

## 🧠 Quick Concepts

- **ROC-AUC:** ranking quality across thresholds.
- **Gradient descent:** iterative optimization minimizing loss.
- **Hyperparameter tuning:** GridSearch/RandomSearch/Optuna with CV.
- **Ensemble:** combining models for better performance.

---

[⬅️ Back to Interview Prep](./README.md)
