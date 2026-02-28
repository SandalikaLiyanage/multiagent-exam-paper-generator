# Topic: Advanced Linear Regression & OLS
# Module: Big Data Analytics
# Source: Lecture Transcription
# Week: 4

---

## 1. Finding the Best Fit Line: Ordinary Least Squares (OLS)

When modeling the relationship between two variables (e.g., Advertising Spend vs. Sales), multiple lines can be drawn. To find the "best" line, the distance between the actual data points and the predicted line must be minimized.

### A. Understanding the Error (Residual)

For every data point $i$, there are two values:

- **Actual Value ($y_i$):** The observed value
- **Predicted Value ($\hat{y}_i$):** The value estimated by the regression line
- **Residual ($e_i$):** The vertical distance between actual and predicted values  

$$
e_i = y_i - \hat{y}_i
$$

### B. Sum of Squared Errors (SSE)

Errors are squared because residuals can be both positive and negative; squaring prevents them from canceling out.

**Goal:**
$$
SSE = \sum (y_i - \hat{y}_i)^2
$$

**Method:**  
Ordinary Least Squares (OLS) uses calculus (partial derivatives) to find the optimal values of:
- $\beta_0$ (intercept)
- $\beta_1$ (slope)

that minimize the SSE.

---

## 2. Partitioning Variability: SST, SSR, and SSE

In regression, total variability is divided into explained and unexplained components:

- **SST (Total Sum of Squares):** Total variation of actual values around the mean  
  $$
  y_i - \bar{y}
  $$

- **SSR (Regression Sum of Squares):** Variation explained by the regression line  
  $$
  \hat{y}_i - \bar{y}
  $$

- **SSE (Error Sum of Squares):** Unexplained variation  
  $$
  y_i - \hat{y}_i
  $$

**Relationship:**
$$
SST = SSR + SSE
$$

---

## 3. Multiple Linear Regression (MLR)

Multiple Linear Regression uses two or more independent variables to predict a numerical target.

$$
Y = \beta_0 + \beta_1X_1 + \beta_2X_2 + \cdots + \beta_nX_n + \epsilon
$$

### Practical Example: House Price Prediction

**Equation:**
$$
Price = 50{,}000 + 100(\text{Size}) + 25{,}000(\text{Bedrooms}) - 1{,}000(\text{Age})
$$

**Interpretation:**
- **Size:** Each additional square foot increases the price by \$100
- **Bedrooms:** Each additional bedroom increases the price by \$25,000
- **Age:** Each additional year decreases the price by \$1,000

---

## 4. The Five Core Assumptions of MLR

Before trusting an MLR model, the following assumptions must be satisfied:

| Assumption | Description | How to Test |
|----------|------------|------------|
| Linearity | Relationship between $X$ and $Y$ is linear | Scatter plots |
| Homoscedasticity | Constant variance of residuals | Residual vs Predicted plot |
| Normality | Residuals follow a normal distribution | Q–Q plot or histogram |
| Independence | Observations are independent | Durbin–Watson test |
| No Multicollinearity | Predictors are not highly correlated | Variance Inflation Factor (VIF) |

---

## 5. Performance Metrics

To evaluate how well the regression model performs:

- **$R^2$ (Coefficient of Determination):**  
  Measures the proportion of variance explained by the model  
  *(e.g., $R^2 = 0.85$ means 85% of variability is explained)*

- **RMSE (Root Mean Squared Error):**  
  Measures the average prediction error in original units  
  *(Lower RMSE indicates better performance)*

---