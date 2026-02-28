#Topic: Survival Analysis and Web Analytics

**Module:** Big Data Analytics  
**Source:** Lecture Transcription  
**Week:** 11

---

## Overview

This lecture covers two important branches of Big Data Analytics:

- **Survival Analysis** (Time-to-Event Analysis)
- **Web Analytics**

Survival Analysis focuses on modeling the time until a specific event occurs while handling the challenge of **censored data**.  

Web Analytics examines digital footprints to understand user behavior on websites and optimize business outcomes and **Return on Investment (ROI)**.

---

# 1. Survival Analysis (Time-to-Event Analysis)

Survival Analysis measures the duration between:

- **Exposure (Starting Point)**
- **Event of Interest (End Point)**

---

## Key Concepts

- **Exposure:** Starting point of observation  
  (e.g., diagnosis date, hire date, graduation date)

- **End Point:** Occurrence of the event  
  (e.g., death, resignation, finding a job)

- **Censoring:** Occurs when the event has not happened for a subject by the end of the study.

### Types of Censoring

- **Right Censoring:**  
  Most common type.  
  Event occurs after the study ends or subject is lost to follow-up.

- **Left Censoring:**  
  Event happened before observation began.

- **Interval Censoring:**  
  Event occurred between two known observation points  
  (e.g., between two annual medical checkups).

---

## Truncation

- Subjects are completely excluded from the dataset.
- Happens when event time falls outside the study’s admission window.
- Example: Including only Stage III cancer patients in a study.

### Censoring vs. Truncation

- **Censoring:** Incomplete information but subject is included.
- **Truncation:** Subject is excluded entirely.

---

## Analytical Methods

### Kaplan-Meier Estimator
- Non-parametric method.
- Estimates survival probability over time.
- Produces a **staircase-shaped survival curve**.

### Cox Proportional Hazards Model
- Semi-parametric model.
- Identifies how different factors (e.g., age, treatment type) affect survival time.

---

# 2. Web Analytics

Web Analytics involves collecting and analyzing website interaction data to understand user behavior and improve performance.

---

## Categories of Web Analytics

### On-site Analytics
Measures activities within the website:
- Page views
- Session duration
- Click paths
- Drop-off points

### Off-site Analytics
Measures visibility and reputation across the internet:
- Search engine rankings
- Social media mentions
- Referral sources
- Backlinks

---

## Key Metrics and KPIs

- **Page Views:** Total number of page loads.
- **Unique Page Views:** Page views counted per individual user/session.
- **Bounce Rate:** Percentage of visitors who leave after viewing only one page.
- **Conversion Rate:** Percentage of users who complete a desired action (purchase, signup, etc.).
- **Session:** A defined period of user interaction.
- **Traffic Sources:** Origin of users (Organic Search, Paid Ads, Social Media, Direct).

---

## The Web Analytics Life Cycle

1. **Set Business Goals**  
   Define measurable objectives (e.g., increase revenue).

2. **Collect Data**  
   Use tools such as Google Analytics.

3. **Process Data**  
   Convert raw data into KPIs and visual dashboards.

4. **Develop Strategy**  
   Make improvements based on insights (e.g., redesign checkout page).

5. **Experiment and Test**  
   Use A/B testing to validate changes.

---

# Examples

- **Healthcare:** Using Kaplan-Meier curves to compare effectiveness of cancer treatments.
- **Airlines:** Analyzing complaint themes such as "baggage issues" or "flight delays."
- **E-commerce:** Identifying the checkout page as the main drop-off point.
- **Manufacturing:** Measuring time until machine part failure to set warranty periods.

---

# Important Notes

- **Informative Data:** Censored data is not useless. It tells us the subject survived at least until a specific time.
- **Limitations of Web Analytics:**
  - Data can be skewed by ad blockers or cookie restrictions.
  - Analytics shows *what* happened, but tools like heat maps and surveys help explain *why*.
- **Data Privacy:** Must comply with laws (e.g., GDPR) to protect users and avoid penalties.

---

# Exam-Relevant Points

- Define **Censoring** and distinguish between:
  - Right Censoring
  - Left Censoring
  - Interval Censoring

- Explain the difference between:
  - **Censoring (Incomplete Information)**
  - **Truncation (Excluded Subjects)**

- Contrast **On-site vs. Off-site** web analytics.

- Define common KPIs:
  - Bounce Rate
  - Conversion Rate
  - ROI

- Explain the role of the **Kaplan-Meier Estimator** in visualizing time-to-event data.
