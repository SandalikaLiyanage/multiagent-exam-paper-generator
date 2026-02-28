# Topic: Data Collection, Sampling, and Pre-processing
## Module: Big Data Analytics
**Source:** Lecture Transcription  
**Week:** 2

---

## Overview

This lecture focuses on the foundational stages of the data analytics lifecycle:
**data collection, sampling, and pre-processing**.

The instructor emphasizes the principle of **Garbage In, Garbage Out (GIGO)**, highlighting that meaningful insights are impossible without high-quality data.

The session covers:
- Identifying data sources
- Sampling techniques (especially stratified sampling)
- Data cleaning and pre-processing:
  - Handling missing values
  - Detecting and treating outliers
  - Feature scaling

---

## Key Concepts

- **Data Sources:**  
  Transactional (structured), Unstructured (emails, video), Expert-based, Data Poolers, Public Data

- **Sampling:**  
  Selecting a representative subset of a population due to cost, resource, or reachability constraints

- **Data Cleaning:**  
  Filtering messy, inconsistent, or incomplete data

- **Handling Missing Values:**  
  Imputation (Mean/Median/Mode), Deletion, or treating “Missing” as a category

- **Outlier Treatment:**  
  Detection using Z-Score, IQR, or visualization, followed by removal, replacement, or retention

- **Feature Scaling:**  
  Normalization (Min–Max) or Standardization (Z-score)

---

## Detailed Explanation

### 1. Data Sources in Big Data

The lecture identifies five primary data origins:

- **Transactional Data:**  
  Structured records (purchases, payments) stored in relational databases

- **Unstructured Data:**  
  Emails, web pages, audio, and video requiring extensive processing

- **Expert-based Data:**  
  Qualitative knowledge from domain experts (e.g., brand managers)

- **Data Poolers:**  
  Third-party companies providing aggregated datasets or scores

- **Public Data:**  
  Government or institutional data (e.g., GDP reports, crime statistics)

---

### 2. Sampling Techniques

Processing entire Big Data sets is often impractical due to cost or technical limitations.

#### Stratified Sampling

- Used when data is **imbalanced**
- Population is divided into **strata**
- Samples are drawn proportionally from each group

**Example:**  
In fraud detection, only ~1% of transactions may be fraudulent.  
Random sampling might miss fraud entirely, whereas stratified sampling ensures fraud cases are represented.

---

### 3. Data Pre-processing and Cleaning

Real-world data is inherently messy. Pre-processing converts raw data into an accurate and usable format.

---

### Handling Missing Values

Missing values occur due to:
- System failures
- Privacy concerns (e.g., income not disclosed)
- Data entry errors

**Techniques:**
- **Imputation:**  
  - Mean / Median (numerical)
  - Mode (categorical)
- **Deletion:**  
  Removing rows or columns (risky if data loss is significant)
- **Meaningful Missingness:**  
  Retaining null values when absence itself carries information

---

### Outlier Detection and Treatment

Outliers are data points that differ significantly from most observations.

#### Detection Methods
- **Z-Score:**  
  $|Z| > 3$ typically indicates an outlier
- **IQR (Interquartile Range):**  
  Values beyond $1.5 \times IQR$
- **Visualizations:**  
  Scatter plots, histograms, box plots

#### Treatment Options
- **Remove:** If caused by error
- **Replace:** Impute with median or mean
- **Retain:** If representing valid rare events (e.g., financial crashes)

---

### Feature Scaling

Scaling is required when features have different ranges (e.g., Age vs Salary).

#### Min–Max Scaling (Normalization)
Rescales data to a fixed range (usually 0–1):

$$
x_{scaled} = \frac{x - x_{min}}{x_{max} - x_{min}}
$$

#### Standardization (Z-score Scaling)
Centers data around mean 0 and standard deviation 1:

$$
z = \frac{x - \mu}{\sigma}
$$

---

## Examples

- **Broken Bricks Analogy:**  
  Poor data quality leads to unstable analytical models

- **Age Outlier:**  
  An age of 500 years is invalid and must be removed

- **Stratified Sampling Jar:**  
  990 white marbles and 10 black marbles → random sampling may miss black marbles

- **Categorization:**  
  - Young: 0–25  
  - Adult: 26–45  
  - Senior: 46+

---

## Important Notes

- **Justification:**  
  Every cleaning step must be documented

- **Verification:**  
  Perform accuracy checks after pre-processing

- **Resource Constraints:**  
  Sampling is often driven by budget, hardware, or software limits

---

## Exam-Relevant Points

- **Definitions:**  
  Descriptive vs Diagnostic vs Predictive vs Prescriptive analytics

- **Calculations:**  
  Z-Score computation and IQR-based outlier detection

- **Method Selection:**  
  Median preferred over Mean for skewed data

- **Scaling Logic:**  
  Min–Max scaling is sensitive to outliers due to reliance on extremes

- **Data Types:**  
  Identify whether data (e.g., PDF claim forms) is structured, semi-structured, or unstructured
