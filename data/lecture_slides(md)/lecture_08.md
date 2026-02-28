# Text and Sentiment Analytics I

## Module: Natural Language Processing (NLP)  
**Source:** Lecture Slides  
**Week:** 8  

---

# Overview

This lecture introduces the fundamentals of **Text Analytics** and **Sentiment Analysis**, focusing on converting **unstructured text** into **structured, machine-readable data**.

Key themes:

- Majority of modern data is unstructured
- NLP techniques are required for analysis
- Text pre-processing pipeline
- Document Term Matrix (DTM)
- Sentiment polarity and emotion detection

Goal: Transform raw text into actionable business insights.

---

# Key Concepts

## Text Analytics
Process of extracting meaningful patterns and insights from text data.

## Unstructured Data
Data without a predefined format.

Examples:
- Emails
- Social media posts
- Customer reviews
- Web content

## Tokenization
Breaking text into smaller units (tokens), typically words.

## Stop Words
Common words removed during pre-processing because they carry little meaning.

Examples:
- the
- is
- at
- and

## Document Term Matrix (DTM)
Matrix representing term frequency across documents.

## Sentiment Polarity
Orientation of opinion in text:

- Positive
- Negative
- Neutral

---

# The Challenge of Unstructured Data

Traditional data:
- Organized in tables (rows & columns)

Big Data:
- Mostly unstructured
- Massive text volume

Sources include:
- Social networks
- Internet records
- Citation databases
- Biological text processing systems

Objective:
Convert raw text → structured insights → management decisions

---

# Text Pre-Processing Pipeline

Before analysis, text must be cleaned.

## 1. Case Conversion
Convert all text to lowercase.

Example:
- "Apple" and "apple" treated as same token

## 2. Tokenization
Split sentences into words.

Example:
"The sky is blue" → ["the", "sky", "is", "blue"]

## 3. Noise Removal
Remove:
- Special characters
- HTML tags
- Numbers (if irrelevant)

## 4. Stop-Word Removal
Remove frequent, low-information words.

Reduces dimensionality.

## 5. Stemming / Lemmatization
Reduce words to root form.

Example:
- "shining" → "shine"
- "running" → "run"

---

# Vectorization and Document Term Matrix (DTM)

Text must be converted into numerical form.

## Structure of DTM

- Rows → Documents (d1, d2, d3…)
- Columns → Unique words (terms)
- Values → Frequency count of term in document

## Term Frequency

Each cell shows:

Number of times a word appears in a document.

---

# Example: Document Term Matrix

Documents:

- d1: "The sky is blue"
- d2: "The sun is bright today."
- d3: "The sun in the sky is bright."
- d4: "We can see the shining sun, the bright sun."

In d4:
- "sun" → 2 times
- "bright" → 1 time
- "shining" → 1 time

These frequencies populate the row for d4 in the DTM.

---

# Sentiment Analysis Fundamentals

Sentiment analysis detects the emotional tone of text.

## Basic Classification

- Positive
- Neutral
- Negative

## Beyond Polarity

Advanced sentiment analysis detects:

### Emotions
- Happy
- Sad
- Angry

### Urgency
- Urgent
- Not urgent

### Intent
- Interested
- Not interested

---

# Sentiment Polarity Examples

## Negative
"Totally dissatisfied with the service. Worst customer care ever."

## Neutral
"Good job but I will expect a lot more in future."

## Positive
"Brilliant effort guys! Loved your work."

---

# Important Notes

## Human Language Complexity

Text analysis is difficult because of:
- Sarcasm
- Slang
- Context dependency
- Ambiguity

## Business Applications

Sentiment analysis is used for:

- Brand reputation monitoring
- Social media analytics
- Customer feedback analysis
- Real-time trend tracking

---

# Exam-Relevant Points

## Sentiment Detection Process

Detection → Classification → Application

## DTM Interpretation

Be able to:
- Construct a small DTM
- Interpret term frequencies

## Polarity vs Emotion

Polarity:
- Positive / Negative / Neutral

Emotion:
- Happy / Sad / Angry

## Stop Words

Removed because:
- High frequency
- Low information value

## Business Use Case

Example:
A company monitors social media sentiment to evaluate brand reputation.
