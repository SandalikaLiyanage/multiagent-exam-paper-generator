# Predictive Analytics

## Module: Types of Analytics and Modeling Techniques  
**Source:** Lecture Slides  
**Week:** 3  

---

## Overview

This lecture transitions from Descriptive Analytics to advanced **Predictive Analytics**, which focuses on forecasting future outcomes.

While previous weeks summarized past events, this session explores how:

- Historical data  
- Statistical modeling  
- Machine learning  

are used to identify future risks and opportunities.

The predictive modeling workflow includes:

1. Data collection  
2. Data cleaning and preparation  
3. Model development  
4. System integration  

Key focus areas:
- Target Variable definition  
- Data types (Qualitative vs Quantitative)  
- Regression Analysis  
- Correlation vs Causation  

---

# Key Concepts

## Predictive Analytics
The use of historical data, statistical modeling, and machine learning to predict future outcomes.

## Target Variable
The specific feature of a dataset that the analyst wants to predict or understand.

## Supervised Machine Learning
A learning process that requires labeled data (target variable) to map inputs to known outcomes.

## Regression
A statistical method used to analyze the relationship between a dependent (target) variable and one or more independent variables.

## Classification
Used when the target variable is categorical (e.g., "Spam" vs "Not Spam").

## Neural Networks
AI-driven models designed to handle complex patterns and relationships.

---

# The Hierarchy of Analytics

Organizations move through increasing levels of value:

## 1. Descriptive
Explains what is happening (real-time reporting).

## 2. Diagnostic
Explains why it is happening (Root Cause Analysis).

## 3. Predictive
Forecasts what is likely to happen using historical data.

## 4. Prescriptive
Recommends what to do next using advanced algorithms.

---

# Data Classification for Modeling

Selecting the correct model depends on data type.

## Qualitative (Categorical)

### Nominal
Named categories without order.  
Example: Gender

### Ordinal
Categories with order.  
Example: Grades (Excellent, Good, Average)

---

## Quantitative (Numerical)

### Discrete
Specific countable numbers.  
Example: Number of students

### Continuous
Any numeric value within a range.  
Example: Height, weight

---

# Importance of the Target Variable

A predictive model exists to predict a defined target.

## Supervised Learning Requirement
Without a labeled target, supervised models cannot function.

## Clarity
If the target is poorly defined, the model results will be meaningless.

---

# Predictive Modeling Techniques

## 1. Decision Trees
Split data into subsets based on feature conditions.

## 2. Regression
Used when the target variable is numerical.

## 3. Neural Networks
Used for complex nonlinear pattern recognition.

---

# Regression Analysis

Regression relates a dependent variable \(Y\) to independent variables \(X\).

## Linear Regression Equation

\[
Y = \beta_0 + \beta_1X_1 + \beta_2X_2 + \dots + \epsilon
\]

### Components

- \(Y\) — Dependent (Target) Variable  
- \(\beta_0\) — Intercept (value of Y when X = 0)  
- \(\beta_1\) — Coefficient (relationship strength)  
- \(X\) — Independent Variable(s)  
- \(\epsilon\) — Error term  

---

# Types of Regression

## Simple Linear Regression
One independent variable predicting one dependent variable.

## Multiple Linear Regression
Two or more independent variables predicting one target variable.

---

# Example: Body Weight Prediction

Predicting body weight based on height.

\[
wgt = 80 + 2(hgt)
\]

### Interpretation

- If height increases by 1 inch  
- Weight increases by 2 pounds  
- 80 is the baseline constant  

---

# Classification Examples

## Binary Classification
Spam vs Not Spam

## Multiclass Classification
Dog vs Cat vs Horse vs Bird

---

# Regression vs Correlation

| Feature | Regression | Correlation |
|----------|------------|-------------|
| Focus | How one variable affects another (causal modeling) | Degree of relationship |
| Output | Equation (e.g., \(Y = a + bX\)) | Single statistic (r value) |
| Direction | One-way prediction (Y from X) | Interchangeable \(corr(x,y) = corr(y,x)\) |

---

# Exam-Relevant Points

## Predictive Workflow
1. Data collection  
2. Cleaning / Combination  
3. Model development  
4. Integration  

## Variable Identification
- Regression → Numerical target  
- Classification → Categorical target  

## Equation Anatomy
Be able to identify:
- Dependent variable  
- Intercept  
- Coefficient  
- Independent variable  
- Error term  

## Linear Regression Goal
Fit a straight line that minimizes prediction error.

## Correlation Limitation
Correlation does not imply causation.  
Regression models directional influence.
