# Topic: Predictive Analytics, Linear Regression Assumptions, and Classification Models
## Module: Big Data Analytics
**Source:** Lecture Transcription  
**Week:** 5

---

## Overview

This lecture focuses on the transition from **descriptive** to **predictive analytics** within the Big Data framework.

It includes:
- Review of **Multiple Linear Regression (MLR)**
- The **five core assumptions** required for regression validity
- Introduction to **Classification models**, especially Logistic Regression
- Evaluation metrics including **Confusion Matrix** and **ROC–AUC**

---

## Key Concepts

- **Multiple Linear Regression (MLR):**  
  Modeling a numerical dependent variable using multiple predictors

- **Regression Assumptions:**  
  Linearity, Homoscedasticity, Multivariate Normality, Independence of Errors, No Multicollinearity

- **Adjusted $R^2$:**  
  Penalizes unnecessary predictors in multiple regression

- **Logistic Regression:**  
  Classification algorithm mapping linear combinations to probabilities using a sigmoid function

- **Confusion Matrix:**  
  Evaluates classification using TP, FP, TN, FN

- **ROC Curve & AUC:**  
  Measures model’s ability to distinguish between classes

---

## Detailed Explanation

---

## 1. Multiple Linear Regression (Recap)

Multiple Linear Regression models the relationship between a **numerical target variable** and multiple **predictor variables**.

The goal is to minimize the **Sum of Squared Errors (SSE)** using **Ordinary Least Squares (OLS)**.

---

## 2. The Five Assumptions of Linear Regression

### 1️⃣ Linearity
- **Assumption:** Predictors have a linear relationship with the target  
- **Check:** Scatter plots or residual plots (random scatter expected)  
- **Fix:** Transform variables (log, square root) or use non-linear models (Decision Trees, Random Forests)

---

### 2️⃣ Homoscedasticity
- **Assumption:** Constant variance of residuals  
- **Check:** Residual plots (no funnel/cone shape)  
- **Fix:** Box–Cox transformation or Weighted Least Squares

---

### 3️⃣ Multivariate Normality
- **Assumption:** Residuals follow a normal distribution  
- **Check:** Histogram or Q–Q plot (points near diagonal)  
- **Fix:** Remove outliers or use non-parametric models

---

### 4️⃣ Independence of Errors
- **Assumption:** Errors are not correlated (no autocorrelation)  
- **Check:** Durbin–Watson test  
  - Values ≈ 2 → No autocorrelation  
  - Values $< 1$ or $> 3$ → Strong autocorrelation  
- **Fix:** Add lag variables or use time-series models (ARIMA)

---

### 5️⃣ Lack of Multicollinearity
- **Assumption:** Predictors should not be highly correlated  
- **Check:**  
  - Correlation matrix / heatmap  
  - Variance Inflation Factor (VIF)  
  - VIF $> 10$ → Serious multicollinearity  
- **Fix:** Remove redundant predictors or combine into an index

---

## 3. Model Evaluation: Adjusted $R^2$

- **Problem with $R^2$:**  
  Always increases when predictors are added—even irrelevant ones

- **Adjusted $R^2$:**  
  - Penalizes model complexity  
  - Increases only if a new variable improves explanatory power beyond chance

---

## 4. Classification Models: Logistic Regression

Classification models predict **categorical outcomes** (e.g., Yes/No).

### Sigmoid Function
Logistic Regression uses a sigmoid function to map values into probabilities:

- Output range: **0 to 1**
- Represents probability of the positive class

### Decision Threshold
- Default cutoff: **0.5**
- Can be adjusted based on business needs

---

## 5. Evaluation Metrics for Classification

### Confusion Matrix Components
- **True Positive (TP):** Correct positive prediction  
- **False Positive (FP):** Type I Error  
- **False Negative (FN):** Type II Error  
- **True Negative (TN):** Correct negative prediction  

### Metric Formulas

- **Accuracy:**  
  $$
  \frac{TP + TN}{Total}
  $$

- **Precision:**  
  $$
  \frac{TP}{TP + FP}
  $$

- **Recall (Sensitivity):**  
  $$
  \frac{TP}{TP + FN}
  $$

- **Specificity:**  
  $$
  \frac{TN}{TN + FP}
  $$

- **F1 Score:**  
  $$
  \frac{2 \times Precision \times Recall}{Precision + Recall}
  $$

---

### ROC Curve and AUC
- **ROC Curve:** Plots TPR vs FPR  
- **AUC Interpretation:**  
  - 1.0 → Perfect model  
  - 0.5 → Random guessing

---

## Examples

- **House Price Prediction:**  
  Multicollinearity between house size and number of rooms

- **Education vs Income:**  
  Heteroscedasticity due to wider income variance at higher education levels

- **Customer Churn:**  
  Binary classification using probability threshold (0.5)

---

## Important Notes

- **Outliers:**  
  Can distort normality and variance assumptions

- **Threshold Selection:**  
  Adjust thresholds based on business risk tolerance

- **Metric Selection:**  
  Accuracy is misleading in imbalanced datasets; prefer F1 or AUC

---

## Exam-Relevant Points

- Difference between $R^2$ and Adjusted $R^2$
- Identifying and fixing MLR assumptions
- Computing Accuracy, Precision, Recall, and F1 from a Confusion Matrix
- Role of the Sigmoid function in Logistic Regression
- Interpreting ROC curves and AUC values
