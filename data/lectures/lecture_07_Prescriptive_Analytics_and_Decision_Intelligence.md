# Topic: Prescriptive Analytics and Decision Intelligence
# Module: Big Data Analytics
# Source: Lecture Transcription
# Week: 7

---

## Overview

This lecture introduces **Prescriptive Analytics**, the most advanced stage of the data analytics maturity model.  

- **Descriptive Analytics** explains the past.  
- **Predictive Analytics** forecasts the future.  
- **Prescriptive Analytics** recommends specific actions to achieve optimal business outcomes.  

The lecture covers definitions, core branches (Optimization and Heuristics), supporting disciplines (AI, ML, and Operations Research), and real-world applications.

---

## Key Concepts

- **Prescriptive Analytics** – A decision-making phase that recommends actions using data, predictive models, and business constraints.
- **Optimization** – A mathematical method for finding the best solution under constraints.
- **Heuristics** – Rule-based decision-making approaches based on experience and practical logic.
- **Operations Research (OR)** – Analytical discipline focused on resource allocation and decision optimization.
- **Objective Function** – A formula to maximize or minimize (e.g., profit, cost).
- **Constraints** – Real-world limits (budget, time, staff).
- **Decision Intelligence** – The transition from insights to automated decision-making.
- **Lakehouse Architecture (Recap)** – Unified data platform enabling advanced analytics (e.g., Microsoft Fabric, Databricks).

---

## Detailed Explanation

### 1. The Analytics Hierarchy

| Type | Question Answered | Focus |
|------|-------------------|--------|
| Descriptive | What happened? | Historical analysis |
| Predictive | What might happen? | Forecasting |
| Prescriptive | What should we do? | Action & optimization |

Prescriptive analytics builds upon predictive models and adds decision logic.

---

### 2. Core Branches of Prescriptive Analytics

### A. Optimization

Optimization seeks the mathematically optimal solution.

Used when:
- Problems involve many interacting variables.
- Human intuition is insufficient.
- Precision is critical.

#### Components:

- **Objective Function**  
  Maximize or minimize a measurable goal.

- **Constraints**  
  Budget limits, workforce capacity, time restrictions.

- **Algorithms**
  - Linear Programming  
  - Integer Programming  
  - Nonlinear Optimization  

Optimization guarantees the best possible solution within defined constraints.

---

### B. Heuristics

Heuristics are rule-based shortcuts.

- Faster but not mathematically optimal.
- Based on domain knowledge and experience.
- Suitable for simpler or time-sensitive decisions.

**Example:**  
“If inventory drops below 20%, reorder immediately.”

#### Limitations:
- Static and non-adaptive.
- May fail under changing market conditions.

---

## Supporting Disciplines

Prescriptive analytics integrates multiple fields:

- **Mathematics & Statistics** – Probability, modeling relationships.
- **Operations Research** – Scheduling, allocation, routing.
- **Machine Learning** – Pattern learning for dynamic recommendations.
- **Natural Language Processing (NLP)** – Sentiment analysis for decision prioritization.
- **Image Processing** – Automated defect detection and maintenance prescription.

---

## Decision-Making Approaches: Hypothesis-Driven vs Prescriptive

| Feature | Hypothesis-Driven Approach | Prescriptive Analytics |
|----------|----------------------------|------------------------|
| Starting Point | Expert assumption | Data-driven modeling |
| Decision Flow | Tests one idea | Simulates multiple scenarios |
| Data Needs | Small, targeted | Large, comprehensive |
| Constraints | Often informal | Explicitly modeled |
| Output | Validation (True/False) | Optimized action plan |

---

## Examples

- **Delivery Logistics**  
  Minimize fuel and delivery time while respecting driver-hour limits.

- **Streaming Platforms (Netflix/YouTube)**  
  Recommend content to maximize engagement.

- **Banking (Fraud Detection)**  
  Decide whether to block, verify, or monitor a transaction.

- **Airlines**  
  Dynamic pricing based on demand and competition.

- **Healthcare**  
  Recommend personalized treatment plans based on patient history.

---

## Important Notes

- Prescriptive analytics explicitly integrates constraints into models.
- It represents the transition from insight (analysis) to action (decision).
- Optimization provides precision; heuristics provide speed.
- Lakehouse platforms enable large-scale prescriptive computation.

---

## Exam-Relevant Points

- Compare Predictive vs Prescriptive Analytics.
- Define Objective Function and Constraints.
- Differentiate Optimization and Heuristics (Precision vs Speed).
- Explain how Operations Research supports logistics and scheduling.
- Describe differences between hypothesis-driven and prescriptive modeling.
- Explain why prescriptive analytics is considered the highest level of analytics maturity.

---
