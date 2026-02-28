# Predictive Analytics – II

## Module: Regression Analysis and Model Performance  
**Source:** Lecture Slides  
**Week:** 4  

---

## Overview

This lecture continues predictive analytics by focusing on optimization and evaluation of linear regression models.

Key topics include:

- Identifying the **best-fitted line**
- Least Squares and Ordinary Least Squares (OLS)
- Variance decomposition (SST, SSR, SSE)
- Model performance metrics (R², RMSE)
- Multiple Linear Regression (MLR)
- Assumptions of Linear Regression

The objective is to understand how to build statistically valid and well-performing regression models.

---

# Key Concepts

## Best Fitting Model
The regression line that minimizes total prediction error.

## Least Squares Method
Minimizes the sum of squared differences between observed and predicted values.

\[
\sum_{i=1}^{n}(y_i - \hat{y}_i)^2
\]

## Ordinary Least Squares (OLS)
Estimates regression coefficients by minimizing SSE using partial differentiation.

## SSE (Sum of Squares Error)
Unexplained variability (random error).

## SSR (Sum of Squares Regression)
Explained variability by the model.

## SST (Total Sum of Squares)
Total variability in Y.

\[
SST = SSR + SSE
\]

## R-Squared (\(R^2\))
\[
R^2 = \frac{SSR}{SST}
\]

Proportion of total variance explained by the model.  
Range: 0 to 1.

## RMSE (Root Mean Square Error)
Measures average magnitude of prediction error.

Lower RMSE = Better model.

## Multiple Linear Regression (MLR)
Regression with two or more independent variables predicting one target.

---

# The Best Fitted Line and OLS

## Objective
Minimize total error:

\[
\epsilon_i = y_i - \hat{y}_i
\]

## Least Squares Minimization

\[
\sum_{i=1}^{n}(y_i - \hat{y}_i)^2
\]

## Coefficient Estimation
Intercept (\(\hat{\beta}_0\)) and slope (\(\hat{\beta}_1\)) are derived using OLS.

## Minimization Process
Take partial derivatives of SSE with respect to parameters and set them to zero.

---

# Variance Decomposition

\[
SST = SSR + SSE
\]

- SST → Total variability  
- SSR → Explained variability  
- SSE → Unexplained variability  

---

# Model Performance Metrics

## R-Squared

\[
R^2 = \frac{SSR}{SST}
\]

Interpretation:
- \(R^2 = 1\) → Perfect explanation
- \(R^2 = 0\) → No explanation

Example:
- \(R^2 = 0.85\) → Strong model
- \(R^2 = 0.15\) → Weak model

---

## RMSE

\[
RMSE = \sqrt{MSE}
\]

Represents standard deviation of residuals.

Lower value indicates better performance.

Example:
- RMSE = 9.8 (better)
- RMSE = 14.5 (worse)

---

## Other Metrics

- MAE (Mean Absolute Error)
- MAPE (Mean Absolute Percentage Error)
- MRR (Mean Reciprocal Rank)

---

# Multiple Linear Regression (MLR)

## Equation

\[
Y = \beta_0 + \beta_1X_1 + \beta_2X_2 + \dots + \beta_nX_n + \epsilon
\]

## Pros
- Easy to use
- High interpretability
- Good for small datasets
- Clear effect of each predictor

## Cons
- Not suitable for nonlinear relationships
- Not ideal for huge datasets
- Limited complexity handling

---

# Assumptions of Linear Regression

For statistical validity, five assumptions must hold:

## 1. Linearity
Linear relationship between Y and each X.

## 2. Homoscedasticity
Constant variance of error terms.

## 3. Multivariate Normality
Errors are normally distributed.

## 4. Independence
Observations are independent (no autocorrelation).

## 5. No Multicollinearity
Independent variables are not highly correlated.

---

# Examples

## Exam Score Prediction

\[
Exam\ Score = 75.95 + 3.08 \times (Hours\ Studied)
\]

Interpretation:
Increasing study time by 1 unit increases score by 3.08 units on average.

---

## Height and Weight

\[
Weight = -114.3 + 106.5 \times (Height)
\]

---

## House Price Prediction (MLR)

\[
Price = 550{,}000 + (5100 \times Size) + (525{,}000 \times Bedrooms) + (-51{,}000 \times Age)
\]

---

# Important Notes

## Best Performance Selection
Choose model with smallest RMSE.

## Interpretability
MLR is widely used in business due to clear coefficient interpretation.

---

# Exam-Relevant Points

- Best fit line minimizes SSE.
- Understand relationship: \(SST = SSR + SSE\).
- Interpret R² values correctly.
- Know MLR limitations.
- Be able to list five regression assumptions:
  - Linearity
  - Homoscedasticity
  - Normality
  - Independence
  - No Multicollinearity
