# Topic:Text and Sentiment Analytics

**Module:** Big Data Analytics  
**Source:** Lecture Transcription  
**Week:** 8  

---

## Overview
This lecture marks a shift from structured data (numbers, rows, columns) to the realm of unstructured data, which constitutes approximately 80-90% of all data generated today. The session covers the fundamentals of **Natural Language Processing (NLP)** and **Text Mining**, exploring how machines convert messy human language into structured, analyzable formats.  

Key topics include:  
- The text pre-processing pipeline  
- The difference between qualitative and quantitative text analysis  
- Complexities of sentiment analysis  

---

## Key Concepts

- **Natural Language Processing (NLP):** The technology that interprets human language (grammar, context, and emotion).  
- **Text Mining:** The process of converting unstructured text into structured data to discover patterns or make predictions.  
- **Corpus:** A large collection of digital documents used for analysis (the "dataset" of the NLP world).  
- **Tokenization:** Breaking text into smaller, manageable units like words or sentences.  
- **Sentiment Analysis:** Classifying text based on its emotional polarity (Positive, Negative, Neutral).  

---

## Detailed Explanation

### 1. NLP vs. Text Mining
While often used interchangeably, these fields have distinct roles:  

- **NLP (The Interpreter):** Handles linguistic tasks like identifying nouns, verbs, and grammar. It helps the computer "understand" the language.  
- **Text Mining (The Miner):** Applies data mining techniques to the understood language to find insights, such as common customer complaints or emerging themes.  

### 2. The Text Pre-processing Pipeline
Machines cannot process raw text; it must be cleaned and normalized through several steps:

- **Tokenization:** Segmenting text into "tokens" (words or sentences).  
- **Case Normalization:** Converting all text to lowercase to ensure the machine treats "The" and "the" as the same word.  
- **Stop Word Removal:** Removing high-frequency words that carry little meaning (e.g., "a", "an", "the", "is").  
- **Stemming vs. Lemmatization:**  
  - **Stemming:** Chops off the ends of words to find the root (e.g., "running" → "run"). Fast but can produce non-dictionary words.  
  - **Lemmatization:** Uses a dictionary to find the linguistically correct base form (e.g., "better" → "good"). More accurate but computationally expensive.  
- **Regular Expressions (RegEx):** A pattern-matching language used to identify and extract specific items like dates, emails, or phone numbers.  

### 3. Document-Term Matrix (DTM)
To apply mathematical models (like regression or classification), text must be converted into a numerical format.  

- Rows represent individual documents  
- Columns represent unique words (vocabulary)  
- Cells contain the frequency of a word within a document  

### 4. Sentiment Analysis
A classification task where a model is trained to predict the emotional tone of text.  

- **Supervised Learning:** Training a model on thousands of reviews labeled "Positive" or "Negative".  
- **Contextual Challenges:** Meaning changes with context. For example, "Interest rates are falling" is positive for a borrower but negative for a retiree.  

---

## Examples
- **Airlines:** Analyzing thousands of tweets to detect negative sentiment regarding "flight delays" or "food quality" to prioritize customer support.  
- **E-commerce:** Automatically filtering spam emails or categorizing product reviews on platforms like Daraz.  
- **Ride-Hailing (PickMe):** Using pattern recognition to find that "delivery delay" is the most frequent complaint without manually reading every review.  
- **Spacy/NLTK:** Using Python libraries to perform Word Tokenization (splitting "The movie was amazing" into five distinct units).  

---

## Important Notes
- **Text as Unstructured Data:** Text lacks a fixed length or format, making it impossible to run standard SQL queries on a paragraph without pre-processing.  
- **Sarcasm and Context:** One of the greatest challenges for machines is understanding sarcasm (e.g., "Great job!" said ironically) or domain-specific meanings.  
- **NLTK (Natural Language Toolkit):** The primary Python library used for these tasks, offering built-in resources for stop words and corpora.  

---

## Exam-Relevant Points
- Identify the relationship: NLP interprets meaning; Text Mining extracts insights.  
- Compare **Stemming** and **Lemmatization**: Know which one is faster (Stemming) and which one is linguistically accurate (Lemmatization).  
- Predictive vs. Pattern Recognition:  
  - **Prediction:** Supervised (Sentiment analysis, Spam filters).  
  - **Pattern Recognition:** Unsupervised (Clustering topics, document grouping).  
- Tokenization Logic: How machines identify sentence boundaries (periods followed by capital letters) and the potential for errors (e.g., "Dr. Silva").  
- DTM Construction: Be prepared to fill in a Document-Term Matrix based on a short set of provided sentences.  
