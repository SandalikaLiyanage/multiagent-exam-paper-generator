# Survival Analysis (Big Data Analytics Recap)

## Module: Big Data Analytics  
**Source:** Lecture Slides  
**Week:** 11

---

# Overview

Survival Analysis is a specialized branch of statistics used in **Big Data Analytics** to study **time-to-event data**.  

Focus: **Duration until a specific event occurs**, such as:

- Device failure  
- Medical outcomes (death, recovery)  
- Staff promotion or churn  

Key considerations:

- **Exposure:** When the “clock starts” for a subject  
- **Event:** When the “clock stops”  
- **Censoring & Truncation:** Data limitations that affect analysis  

Methods for survival analysis include:

- **Kaplan-Meier curve** for visualization  
- Statistical methods (Non-parametric, Semi-parametric, Parametric)  
- Machine Learning methods

---

# Key Concepts

## Survival Analysis (Time-to-Event)
Measures **time elapsed until a particular event**.

## Exposure
The starting point for measuring survival time in a study.

## Event
The outcome being measured, which stops the clock (e.g., death, failure, promotion).

## Censoring
Occurs when the exact **time-to-event is unknown** for an observation:

### Types of Censoring
- **Right Censoring:** Event not observed by study end (\(x < t_i\))  
- **Left Censoring:** Event occurred before study start (\(t_i < x\))  
- **Interval Censoring:** Event occurred within a known time window (\(x_1 < t_i < x_2\))  

## Truncation
Systematic exclusion of observations based on time-to-event:

- **Left Truncation:** Short survival times excluded  
- **Right Truncation:** Long survival times excluded  

## Kaplan-Meier Curve
Non-parametric method to **estimate and visualize survival rates over time**.

---

# Detailed Notes

## Introduction to Survival Analysis
- Also called **time-to-event analysis**  
- Tracks subjects from **exposure** until **event**  
- Time frame must be **relevant to the research question**

## Censoring and Truncation
- **Censoring:** partial information; exact event time unknown  
- **Truncation:** complete exclusion based on time-to-event  

## Survival Analysis Methods

### Non-Parametric
- **Kaplan-Meier**  
- **Nelson-Aalen**  
- Primarily used for **visualization and initial exploration**

### Semi-Parametric
- **Cox Proportional Hazards (Cox-PH)**  
- Variants: Lasso-Cox, Ridge-Cox

### Parametric
- **Accelerated Failure Time (AFT) models**  
- Linear Regression approaches

### Machine Learning
- Survival Trees  
- Random Survival Forests  
- Neural Networks  
- Support Vector Machines (SVM)

---

# Examples

- **Healthcare:** Predict survival time after lung cancer diagnosis  
- **Manufacturing:** Time until component/device failure  
- **Finance:** Time until business failure, staff churn, or promotion  
- **Social/Sports:** Time until divorce, second child, or player substitution  
- **Developmental Studies:** Age when children learn specific tasks  

---

# Important Notes

- **Kaplan-Meier Curves:**  
  - Visualize population decline over time  
  - Each event (e.g., death) represents a fraction of the sample  
  - Example: 1 death in 5 → 20% drop in survival  

- **Data Limitations:**  
  - Distinguish **censoring** (unknown times) from **truncation** (excluded observations)  

---

# Exam-Relevant Points

- **Definition:** Survival Analysis = Time-to-event statistics  
- **Censoring vs. Truncation:** Know the difference  
- **Censoring Directions:**  
  - Right: Event after study  
  - Left: Event before study  
  - Interval: Event between two points  
- **Method Classification:**  
  - Non-parametric → Kaplan-Meier  
  - Semi-parametric → Cox-PH
