# Survival Analysis

## Module: Survival Analysis and Time-to-Event Modeling  
**Source:** Lecture Slides  
**Week:** 10  

---

# Overview

Survival Analysis is a specialized branch of statistics for analyzing **time-to-event data**.  

Unlike standard regression (predicting a numerical value) or classification (predicting a category), survival analysis focuses on **the time elapsed until an event occurs**, such as:

- Death (clinical studies)  
- Equipment failure (engineering)  
- Customer churn (business context)  

Key challenges include **Censoring**, where the exact event time is unknown for some individuals.  

Students are introduced to:

- **Survival Function** \(S(t)\): Probability of surviving past time \(t\)  
- **Hazard Function** \(h(t)\): Instantaneous risk of the event at time \(t\)  

Methods covered include:

- **Non-parametric:** Kaplan-Meier estimator, Nelson-Aalen  
- **Semi-parametric:** Cox Regression (Cox-PH)  
- **Advanced ML methods:** Survival Trees, Random Survival Forests, Neural Networks

---

# Key Concepts

## Survival Analysis
Statistical methods for analyzing the **expected duration of time until one or more events occur**.

## Time-to-Event
Duration from a defined starting point to the occurrence of the event of interest.

## Censoring
Occurs when we have **partial information** about an individual’s survival time, but not the exact event time.

### Types of Censoring
- **Right Censoring:** Event hasn’t occurred by study end or participant drops out  
- **Left/Interval Censoring:** Exact start or interval of the event is unknown

## Survival Function \(S(t)\)
Probability that an individual survives **longer than time \(t\)**.

## Hazard Function \(h(t)\)
Instantaneous rate at which an event occurs, given that the individual **has survived up to time \(t\)**.

## Kaplan-Meier Estimator
Non-parametric statistic used to **estimate and visualize survival curves**.

## Cox Proportional Hazards (Cox-PH) Model
Semi-parametric regression model relating **survival time** to one or more predictor variables.

---

# Detailed Notes

## The Nature of Survival Data
- Survival analysis examines **when** an event occurs, not just **if** it occurs.  
- **Event of Interest Examples:**  
  - Clinical death  
  - Mechanical failure  
  - Customer churn  

### The Problem of Censoring
Censoring is a core challenge in survival analysis:

- **Right Censoring:** Most common; event not observed during study or participant leaves early  
- **Left/Interval Censoring:** Event start or interval unknown

---

## Core Mathematical Functions

### Survival Function \(S(t)\)
\[
S(t) = P(T > t)
\]  
Probability that a subject survives beyond time \(t\).

### Hazard Function \(h(t)\)
\[
h(t) = \lim_{\Delta t \to 0} \frac{P(t \le T < t + \Delta t \mid T \ge t)}{\Delta t}
\]  
Describes the **instantaneous risk of event** at time \(t\).

---

# Survival Analysis Methods

## Non-Parametric
- Do **not assume a specific distribution**  
- **Kaplan-Meier:** Estimates survival curve  
- **Nelson-Aalen:** Estimates cumulative hazard

## Semi-Parametric
- **Cox Regression (Cox-PH):** Analyze effect of multiple variables without assuming baseline hazard shape

## Parametric
- Assume survival time follows a specific distribution (Weibull, Exponential)  
- Includes **Accelerated Failure Time (AFT)** models

## Machine Learning
- Survival Trees  
- Random Survival Forests  
- Deep Learning (Neural Networks)

---

# Visualization with Kaplan-Meier

- **Curve Shape:** Series of steps  
- **Step Drops:** Occur at each event (e.g., death)  
- **Vertical Ticks:** Represent censored observations  

**Examples:**

### Clinical Example: Lung Cancer
- Sample: 5 patients  
- One death → survival drops 20% at that time point

### Business Example: Customer Churn
- Predict "time-to-churn"  
- High-risk customers at Month 6 → offer interventions to extend retention

---

# Important Notes

- **Context of Censoring:** Distinguish between death vs. loss to follow-up  
- **Source Citation:** Diagrams and concepts adapted from Virginia Tech DMKD Tutorial on Survival Analysis

---

# Exam-Relevant Points

- **Survival vs Hazard Function:**  
  - Survival \(S(t)\): Probability of surviving past \(t\)  
  - Hazard \(h(t)\): Instantaneous risk at \(t\)

- **Method Selection:**  
  - Kaplan-Meier → single-variable visualization  
  - Cox-PH → analyze multiple covariates

- **Censoring Identification:** Recognize "Right Censored" cases  

- **KM Curve Interpretation:** Steeper drop → higher event rate → shorter survival  

- **Cox-PH Mathematical Basis:** Semi-parametric; fewer assumptions about baseline hazard than parametric models
