# Predictive Analytics – III

## Module: Classification and Model Evaluation  
**Source:** Lecture Slides  
**Week:** 5  

---

# Overview

This lecture transitions from regression into **classification techniques** and rigorous **model evaluation methods**.

Main focus areas:

- Five assumptions of Linear Regression (diagnostic checklist)
- Logistic Regression for binary classification
- Sigmoid Function
- Confusion Matrix
- Performance Metrics (Accuracy, Precision, Recall, F1)
- ROC Curve and AUC

---

# Key Concepts

## Multiple Linear Regression (MLR)
Model describing relationship between a numerical dependent variable and two or more independent variables using a straight line.

## Homoscedasticity
Residuals must have constant variance across all levels of independent variables.

## Multicollinearity
High correlation among independent variables.  
Checked using:
- Correlation Matrix
- Variance Inflation Factor (VIF)

## Logistic Regression
Classification model that outputs probability of belonging to a category (S-curve).

## Sigmoid Function

Ensures predicted probabilities lie between 0 and 1.

\[
P(Y=1) = \frac{1}{1 + e^{-z}}
\]

## Confusion Matrix
Table comparing actual vs predicted classifications.

## AUC (Area Under Curve)
Measures ability of model to distinguish between classes.  
Range: 0% – 100%

---

# Multiple Linear Regression (Recap)

## Equation

\[
Y = \beta_0 + \beta_1X_1 + \beta_2X_2 + \dots + \beta_nX_n + \epsilon
\]

## Advantages
- Easy to use
- High interpretability
- Effective for small datasets
- Good for non-complex relationships

## Disadvantages
- Not suitable for non-linear relationships
- Not ideal for huge datasets

---

# Five Assumptions of Linear Regression

## 1. Linearity
Linear relationship between Y and each X.  
Checked via scatter plots.

## 2. Homoscedasticity
Constant variance of residuals.

If violated:
- Log transformation
- Weighted regression

## 3. Multivariate Normality
Errors must be normally distributed.

Verification tools:
- Q-Q plot
- Histogram
- Kolmogorov-Smirnov test
- Shapiro-Wilk test

## 4. Independence
Observations must be independent (no autocorrelation).

Test:
- Durbin-Watson test

## 5. No Multicollinearity
Predictors should not be highly correlated.

\[
VIF \ge 10 \Rightarrow \text{Serious multicollinearity problem}
\]

---

# Logistic Regression (Classification)

Unlike linear regression (which can predict values outside 0–1), logistic regression is designed for categorical outcomes.

## Probability Output

Predicts probability of belonging to a class.

Example:
Probability of student admission based on GPA.

## Decision Cutoff

Typically:

\[
0.50
\]

- If probability ≥ 0.50 → Class = Yes
- If probability < 0.50 → Class = No

---

# Confusion Matrix

|                | Predicted Positive | Predicted Negative |
|----------------|-------------------|-------------------|
| Actual Positive | TP | FN |
| Actual Negative | FP | TN |

## Definitions

- **True Positive (TP)** → Correct positive prediction
- **False Positive (FP)** → Type I error
- **False Negative (FN)** → Type II error
- **True Negative (TN)** → Correct negative prediction

---

# Performance Metrics

## Accuracy

\[
Accuracy = \frac{TP + TN}{TP + TN + FP + FN}
\]

## Recall (Sensitivity / TPR)

\[
Recall = \frac{TP}{TP + FN}
\]

## Precision

\[
Precision = \frac{TP}{TP + FP}
\]

## Specificity

\[
Specificity = \frac{TN}{TN + FP}
\]

## F1-Score

\[
F1 = 2 \times \frac{Precision \times Recall}{Precision + Recall}
\]

---

# ROC Curve and AUC

## ROC Curve

Plots:
- True Positive Rate (Sensitivity)
- False Positive Rate:

\[
FPR = 1 - Specificity
\]

## AUC Interpretation

- **100%** → Perfect model
- **75%** → Good model
- **50%** → No predictive power (random)
- **0%** → Inverse/incorrect model

---

# Example: Customer Churn Prediction

Cutoff = 0.50

- John: 0.72 → Yes
- Sophie: 0.56 → Yes
- David: 0.44 → No
- Emma: 0.18 → No
- Bob: 0.36 → No

---

# Important Notes

## Adjusted R-Squared
More reliable than R-Squared.  
Only increases if new variable truly improves model.

## VIF Alert
Any predictor with:

\[
VIF \ge 10
\]

Indicates serious multicollinearity.

---

# Exam-Relevant Points

- Linear regression → Straight line → Numerical target
- Logistic regression → Sigmoid curve → Categorical probability
- Type I error → False Positive
- Type II error → False Negative
- Be able to compute Accuracy, Precision, Recall from Confusion Matrix
- AUC = 0.5 → No separability
- Durbin-Watson test → Checks Independence assumption
