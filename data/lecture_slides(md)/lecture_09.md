# Text and Sentiment Analytics II

## Module: Sentiment and Text Analytics  
**Source:** Lecture Slides  
**Week:** 9  

---

# Overview

This lecture expands upon the principles of text analytics by exploring the complexities of **Sentiment Analysis** (also known as opinion mining or verbatim analysis).  

Key points:  

- Goes beyond basic positive/negative polarity.  
- Detects **specific emotions**, degrees of **urgency**, and **user intentions**.  
- Highlights challenges like **context sensitivity**, **irony and sarcasm**, and **emoji interpretation**.  
- Categorizes sentiment analysis algorithms into **rule-based**, **automatic**, and **hybrid systems**.  
- Explains **Naïve Bayes Classifier**, a supervised machine learning model based on Bayes' Theorem.  
- Provides practical examples like industrial defect rate classification using probabilistic frameworks.  

---

# Key Concepts

## Sentiment Analysis
Process of detecting **positive, negative, or neutral sentiment** in text, often using subjective detection and opinion mining.

## Polarity
The state of having two opposite opinions or aspects, e.g., **Positive vs. Negative**.

## Subjective vs Objective
- **Subjective texts:** Contain explicit sentiments  
  *Example:* "This girl is stunning"  
- **Objective texts:** State facts without sentiment  
  *Example:* "This girl has black hair"

## Irony and Sarcasm
Linguistic forms where intended meaning is **opposite** to literal meaning; difficult to detect automatically.

## Naïve Bayes Classifier
A supervised ML algorithm based on **Bayes' Theorem**, used to classify text documents.

## Posterior Probability
Probability of an event after considering **prior knowledge** and **new evidence**.

---

# Detailed Notes

## Challenges in Sentiment Analysis

- **Importance of Context:** Identical phrases can have opposite polarities depending on context.  
  *Example:* "Absolutely nothing" → Positive if asked what you disliked, Negative if asked what you liked.
- **Irony and Sarcasm:** Differentiate literal vs intended meaning (can be insulting or ridiculous).  
- **Comparisons:** Some require context ("better than nothing") while others don't ("second to none").  
- **Emojis:** Affect sentiment in social media; classified as:
  - Western emojis (1–2 characters, e.g., `:D`)  
  - Eastern emojis (longer, vertical combinations)

## Defining and Classifying Neutrality

Challenges: Consistency in tagging.  
Effective neutrality classification includes:  
- Tagging purely objective texts as neutral.  
- Filtering out irrelevant information.  
- Classifying texts containing wishes as neutral.  

---

# Sentiment Analysis Algorithms

### Rule-based Systems
- Analysis based on **manually defined rules**.  
- Uses NLP techniques like **stemming** and **tokenization**.  

### Automatic Systems
- Rely on **machine learning** to learn sentiment patterns from data.

### Hybrid Systems
- Combine **rule-based** and **automatic** approaches to improve accuracy.  

---

# Machine Learning Approaches

- **Linear Classifiers:** Linear Regression, SVM  
- **Probabilistic Classifiers:** Naïve Bayes, Maximum Entropy, Bayesian Networks  
- **Deep Learning:** RNN, CNN, LSTM/Bi-LSTM, Transformers  
- **Other Methods:** Decision Tree, K-Nearest Neighbor (KNN)  

---

# Naïve Bayes and Bayes' Theorem

**Bayes' Formula:**  

\[
P(A|B) = \frac{P(B|A) P(A)}{P(B)}
\]

**Model Logic:**  
\[
Posterior = \frac{Likelihood \times Prior}{Evidence}
\]

**Application to Text:**  
- Classify a new document \(d\) by computing the probability it belongs to each class \(c\) based on word probabilities in that class vs all documents.

---

# Examples

### Context-Dependent Feedback
- **Question:** What did you DISLIKE about the show?  
- **Feedback:** "Absolutely Nothing."  
- **Result:** Positive sentiment in this context despite the negative literal word "nothing".  

### Bayes Theorem: Ice-cream Defects
- **Machine A1:** 60% stock, 1% defect rate  
- **Machine A2:** 40% stock, 5% defect rate  
- **Total Defect Rate:** 0.026  
- **Naïve Bayes:** If a new ice cream is defective, calculate probability it came from A1 using weighted contribution to overall defect rate.

---

# Important Notes

- **Contextual Necessity:** Polarity can flip depending on context.  
- **Irony Detection:** Differentiating literal vs intended meaning is challenging, especially for insults or sarcasm.

---

# Exam-Relevant Points

- **Multi-Dimensional Sentiment:** Detect emotions (happy/sad), urgency (urgent/not), intentions (interested/not).  
- **Bayes Theorem Components:** Identify likelihood, prior, and evidence.  
- **Automatic System Logic:** Uses feature extraction to turn text into classifier features.  
- **Emoji Classification:** Recognize Western vs Eastern emojis and their importance.  
- **Subjectivity Detection:** Identify objective text as neutral since it lacks explicit sentiment.
