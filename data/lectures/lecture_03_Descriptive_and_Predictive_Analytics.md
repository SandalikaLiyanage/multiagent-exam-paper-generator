# Topic: Descriptive and Predictive Analytics
## Module: Big Data Analytics
**Source:** Lecture Transcription  
**Week:** 3

---

## Overview

This lecture bridges the gap between **Descriptive Analytics** (summarizing the past) and **Predictive Analytics** (forecasting the future). 

It covers:
- Statistical measures for describing data: frequency, central tendency, dispersion, and position
- Predictive modeling workflow, focusing on Linear Regression

---

## 1. Advanced Descriptive Analytics

### A. Measures of Frequency
- **Purpose:** Shows how often a value occurs  
- **Relative Frequency:**  
  $$
  RF = \frac{\text{Frequency}}{\text{Total}}
  $$
- **Cumulative Relative Frequency:** Running total; sums to 1.0

### B. Measures of Central Tendency
- **Mean:** Average value (sum divided by count)  
- **Median:** Middle value in a sorted dataset; average of middle two if even count  
- **Mode:** Most frequent value; dataset can be multimodal

### C. Measures of Dispersion (Spread)
- **Range:** $Max - Min$  
- **Variance ($\sigma^2$):** Average squared distance from the mean  
- **Standard Deviation ($\sigma$):** Square root of variance; same units as data

### D. Measures of Position
- **Percentiles:** Divide data into 100 equal parts  
  - e.g., 90th percentile → better than 90% of the group  
- **Quartiles:** Divide into 4 parts  
  - $Q_1 = 25^{th}$, $Q_2 = Median$, $Q_3 = 75^{th}$  
- **Calculation of k-th quartile:**  
  $$
  P = \frac{k}{4}(n+1)
  $$

### E. Relationship Visualization
- **Contingency Tables:** For two categorical variables (e.g., Gender vs Shopping Preference)  
- **Scatter Plots:** For two numerical variables  
- **Correlation ($r$):** -1 → perfect negative, +1 → perfect positive, 0 → no relationship

---

## 2. Predictive Analytics Fundamentals

Predictive analytics uses historical data and statistical/machine learning models to anticipate outcomes.

### 5-Step Workflow
1. **Data Collection:** Gather historical data  
2. **Cleaning & Combination:** Merge sources, handle errors (GIGO)  
3. **Model Development:** Regression, Neural Networks, etc.  
4. **Integration:** Deploy models into operational systems  
5. **Validation:** Compare predictions vs actual outcomes

### Data Classification for Modeling
- **Numerical (Quantitative):**  
  - **Discrete:** Countable whole numbers (e.g., number of students)  
  - **Continuous:** Measurable values with decimals (e.g., weight, temperature)  
- **Categorical (Qualitative):**  
  - **Nominal:** Labels with no order (e.g., gender, hair color)  
  - **Ordinal:** Labels with rank (e.g., Satisfaction: Poor, Good, Excellent)

---

## 3. Regression Analysis

Regression is a supervised learning method to understand causality between a **Target (Dependent)** and **Predictors (Independent)**.

### A. Linear Regression

- Assumes a straight-line relationship:  
$$
Y = \beta_0 + \beta_1 X + \epsilon
$$

- **Y:** Target (e.g., Salary)  
- **β₀:** Intercept (Y when X=0)  
- **β₁:** Slope (change in Y per unit X)  
- **ε:** Error term (Residual)

### B. Types of Prediction Tasks
- **Classification:** Target categorical  
  - Binary (Yes/No, Spam detection)  
  - Multiclass (Cat vs Dog vs Bird)  
  - Multilabel (e.g., image containing cat and dog)
- **Regression:** Target numerical/continuous (e.g., house prices)

---

## 4. Regression vs. Correlation

| Feature    | Correlation                               | Regression                              |
|------------|-------------------------------------------|----------------------------------------|
| Purpose    | Measures association or strength          | Measures impact or causality           |
| Variables  | No distinction between $X$ and $Y$        | Clear $X$ (Predictor) and $Y$ (Target)|
| Direction  | Two-way (interchangeable)                 | One-way (Causation)                    |
| Output     | Single value ($r$)                        | Equation ($Y = mx + c$)                |

---

## Quiz Summary / Examples

- **Relative Frequency:**  
  $20 \text{ oranges} / 50 \text{ students} = 0.4$  

- **Mode:** Value appearing most often (can be multiple)  

- **Range:** $60k - 40k = 20k$  

- **Percentile:** 75th percentile ($Q_3$) → value below which 75% of data falls
