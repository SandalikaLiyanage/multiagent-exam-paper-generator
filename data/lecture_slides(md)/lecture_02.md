# Data Collection, Sampling, Quality and Pre-Processing

## Module: Data Collection and Analytics Preparation  
**Source:** Lecture Slides  
**Week:** 2  

---

## Overview

This lecture covers the essential first steps of the data analytics lifecycle, focusing on how data is sourced, selected, and prepared for modeling.

It establishes that the quality of analytical results is directly dependent on the quality of the input data — often summarized as:

> **"Poor data = Poor results"**

Students are introduced to diverse data origins including internal transactional systems and external public or unstructured sources.

The lecture emphasizes:
- Strategic sampling for computational efficiency
- Representativeness using techniques like stratified sampling
- Data pre-processing techniques
- The four major categories of analytics

---

# Key Concepts

## Transactional Data
Information derived from day-to-day business operations (purchases, payments), typically stored in **OLTP databases**.

## Stratified Sampling
A method used to preserve the proportions of minority classes (e.g., churners) in skewed datasets.

## Outliers
Extreme observations that differ significantly from the population.  
- Valid outliers  
- Invalid outliers  

## Feature Scaling
Normalizing feature ranges so large numeric values do not dominate model training.

## Z-Score
A statistical measure indicating how many standard deviations a data point is from the mean.

\[
z = \frac{x_i - \mu}{\sigma}
\]

Outlier threshold:
\[
|z| > 3
\]

## Descriptive Analytics
Statistical examination of historical data to reveal past events and interpret business performance.

---

# Detailed Notes

# Data Sources

Big Data analytics uses five main data sources:

## 1. Transactional Data
- Purchases  
- Claims  
- Payments  
- Stored in OLTP systems  

## 2. Data Poolers / Providers
Third-party data providers (e.g., Kantar).

## 3. Unstructured Data
- Text (emails, forms)  
- Images  
- Videos  
Requires significant pre-processing.

## 4. Public Data
- GDP  
- Inflation  
- Unemployment  
- Social media (Twitter, Facebook)  
Must comply with privacy regulations.

## 5. Expert-Based Data
Domain knowledge used for validation and interpretation.

---

# Sampling

Sampling uses a representative subset of customer data for modeling.

## Why Sample?
- Saves computational resources  
- Speeds up analysis  
- Easier model testing  

## Key Considerations
- Time window (recent vs historical data)
- Choosing representative business periods

## Stratified Sampling
Useful for skewed datasets to ensure minority classes are preserved.

---

# Data Cleaning and Pre-Processing

## 1. Missing Values
Options:
- Imputation (replace with estimates)
- Delete record
- Keep if meaningful

## 2. Outlier Detection
Methods:
- Manual sorting  
- Histograms  
- Scatter plots  
- Box plots  
- Statistical tests  

## 3. Outlier Treatment

### Valid Outliers
Example: $1,000,000 CEO salary  
- Retain  
- Use robust models (Decision Trees, Random Forests)

### Invalid Outliers
Example: Age = 300  
- Remove or replace  

## 4. Feature Scaling

### Z-Score Scaling
Best for approximately normal distributions.

### Min-Max Scaling
Best for non-normal distributions but sensitive to outliers.

## 5. Categorization
Used when too many categories exist:
- Binning (interval or frequency)
- Classing
- Grouping

## 6. Duplicates
Check unique IDs.

Solutions:
- Keep first
- Keep last
- Keep most recent record

---

# Main Types of Analytics

## 1. Descriptive Analytics
Explains **what is happening** (real-time reporting).

## 2. Diagnostic Analytics
Explains **why it is happening** (Root Cause Analysis).

## 3. Predictive Analytics
Forecasts **what is likely to happen** using historical data.

## 4. Prescriptive Analytics
Recommends **what to do next** using optimization algorithms.

---

# Descriptive Analysis Techniques

## Measures of Frequency
- Count  
- Percent  
- Frequency tables  

## Measures of Central Tendency
- Mean  
- Median  
- Mode  

## Measures of Dispersion
- Range  
- Variance  
- Standard Deviation  

## Measures of Position
- Percentiles  
- Quartiles  

## Visualization
- Graphs  
- Charts  
- Dashboards  

---

# Examples

## Outlier Detection via Sorting

Dataset:
\[
180, 156, 9, 176, 163, 1827, 166, 171
\]

Sorted:
\[
9, 156, 163, 166, 171, 176, 180, 1827
\]

Outliers: 9 and 1827

---

## Z-Score Formula

\[
z = \frac{x_i - \mu}{\sigma}
\]

Outlier rule:
\[
z > 3 \quad \text{or} \quad z < -3
\]

---

## Percentiles

The \(k^{th}\) percentile \(P_k\) is the value such that:

\[
k\% \text{ of data are below } P_k
\]

Median:
\[
P_{50} = Q_2
\]

---

# IQR Method for Outliers

\[
IQR = Q3 - Q1
\]

Lower fence:
\[
Q1 - 1.5 \times IQR
\]

Upper fence:
\[
Q3 + 1.5 \times IQR
\]

---

# Quartile Position Formula

\[
Q1 = (N+1) \times \frac{1}{4}
\]

\[
Q2 = (N+1) \times \frac{2}{4}
\]

\[
Q3 = (N+1) \times \frac{3}{4}
\]

---

# Important Notes

## Order of Operations
Treat:
1. Errors  
2. Missing values  
Before scaling or standardization.

## Privacy
Follow strict privacy rules when using public/social media data.

## Model Robustness
If retaining valid outliers, use robust models:
- SVM  
- Neural Networks  
- Decision Trees  

---

# Exam-Relevant Points

- Know the four types of analytics.
- Identify structured, semi-structured, and unstructured data.
- Z-score threshold: \(|z| > 3\)
- IQR method and fence calculations.
- Scaling selection (Z-score vs Min-Max).
- Quartile position formulas.
