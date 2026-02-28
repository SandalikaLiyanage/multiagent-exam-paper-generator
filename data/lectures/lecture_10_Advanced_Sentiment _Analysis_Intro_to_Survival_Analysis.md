# Topic: Advanced Sentiment Analysis & Introduction to Survival Analysis

**Module:** Big Data Analytics  
**Source:** Lecture Transcription  
**Week:** 10 (Projected based on semester timeline)  

---

## Overview
This lecture concludes the study of **Sentiment Analysis** by focusing on algorithmic implementations (Rule-based, Machine Learning, and Hybrid) and the mathematical foundation of the **Naive Bayes Classifier**.  

It also introduces **Survival Analysis (Time-to-Event Analysis)**, a statistical method used to determine the time until a specific event occurs, with applications in healthcare, manufacturing, and finance.

---

# 1. Sentiment Analysis Algorithms

Sentiment analysis is categorized into three main families:

## A. Automatic Systems (Machine Learning)
- Relies on data patterns rather than manual rules.
- Learns from labeled datasets (e.g., thousands of "Positive" and "Negative" tweets).
- Classifies new, unseen text based on learned patterns.

## B. Rule-Based Systems
- Uses manually defined linguistic rules.
- Often employs a dictionary-based approach:
  - "good" = +1  
  - "bad" = -1  
- Uses **tokenization** and **stemming** to reduce words to root forms for matching.

## C. Hybrid Systems
- Combines rule-based and machine learning approaches.
- Uses rules for obvious linguistic structures.
- Uses ML models for context-heavy or complex sentences.

---

# 2. Naive Bayes Classifier

Naive Bayes is a probabilistic machine learning model based on **Bayes' Theorem**.

## A. Bayes' Theorem Formula

$$
P(A|B) = \frac{P(B|A)P(A)}{P(B)}
$$

Where:

- **Posterior** \(P(A|B)\): Probability that a document belongs to a class (e.g., Positive) given the words in it.
- **Likelihood** \(P(B|A)\): Probability of observing those words within that class.
- **Prior** \(P(A)\): Probability of the class in the training dataset (e.g., if 60% of data is positive, \(P(A) = 0.6\)).
- **Evidence** \(P(B)\): Overall probability of observing the sentence (often ignored during comparison since it is constant across classes).

## B. The "Naive" Assumption
The model is called **Naive** because it assumes that all words in a sentence are independent of each other.

- Linguistically inaccurate (words influence each other).
- Simplifies calculations.
- Still performs very effectively in practice.

---

# 3. Introduction to Survival Analysis

**Survival Analysis** (Time-to-Event Analysis) measures the time it takes for a specific event to occur.

## A. Key Moments

- **Exposure (Starting Point):** When the clock starts  
  (e.g., diagnosis, graduation, machine startup).

- **Event (Ending Point):** The occurrence of interest  
  (e.g., death, hiring, machine failure).

## B. Censoring: The Missing Data Problem

In real-world studies, the event may not occur for everyone before the study ends.

- **Censored Data:** We only know the subject survived at least until a certain time.
- Traditional averages fail because they exclude individuals who haven't experienced the event.
- Survival analysis incorporates both:
  - Event data  
  - Censored data  

---

# Examples

## Ice Cream Machine (Bayes' Theorem)
Calculating the probability that a defective ice cream came from Machine A vs. Machine B based on:
- Production volume  
- Defect rate  

## Sentiment Comparison
Sentence:  
> "The movie was amazing and enjoyable"

The model calculates likelihoods for:
- "movie"
- "amazing"
- "enjoyable"

It then assigns the class with the highest probability (Positive).

## Healthcare (Survival)
Measuring a **3-year survival rate** for lung cancer patients.  
If 80 out of 100 patients are alive at year three:

**Survival Rate = 80%**

## Manufacturing
Predicting the time until a mobile phone battery becomes unusable.

---

# Important Notes

- **Event Neutrality:** The event can be positive (finding a job) or negative (machine breakdown).
- **Context Polarity:** The same words can have opposite meanings depending on the question.  
  - Question: "What did you dislike?"  
  - Answer: "Nothing" → Positive  
- **Emojis:** Important emotional indicators; should be tokenized and mapped to labels instead of removed as noise.

---

# Exam-Relevant Points

- **Bayes Theorem Calculation:** Be prepared to calculate the probability of a document belonging to a class using given priors and likelihoods.
- **Algorithm Selection:**  
  - Rule-based → Limited data / simple rules  
  - Automatic (ML) → Large labeled datasets  
- **Survival Analysis Basics:** Define Exposure, Event, and Censoring.
- **Interpretation:** Explain why simple averages are misleading for time-to-event data compared to survival rates.
