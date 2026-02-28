# Topic: Advanced Sentiment Analysis and Text Classification

**Module:** Big Data Analytics  
**Source:** Lecture Transcription  
**Week:** 9  

---

## Overview
This lecture explores the real-world complexities of sentiment analysis, moving beyond basic word counting to address human emotions, sarcasm, and linguistic nuances.  

It examines:  
- How computers interpret **subjective vs. objective text**  
- Algorithmic foundations for automating sentiment analysis  
- Focus on the **Naive Bayes classifier** and the role of probability in text mining  

---

## Key Concepts

- **Negation Handling:** The ability of a model to recognize how words like "not" or "never" flip the sentiment of a sentence (e.g., "not bad").  
- **Subjectivity Detection:** Filtering text to determine if it contains an opinion (subjective) or a factual statement (objective) before applying a sentiment classifier.  
- **Sarcasm and Irony:** Significant challenges where the literal meaning of words is opposite to the intended emotional tone.  
- **Lexicon-based vs. Machine Learning Approaches:** Comparing dictionary-dependent scoring systems with data-driven predictive models.  
- **Naive Bayes Classifier:** A probabilistic model based on Bayes' Theorem used to classify text by calculating the likelihood of words belonging to specific categories.  

---

## Detailed Explanation

### 1. Linguistic Complexities in Sentiment Analysis
Sentiment is rarely a simple count of "good" vs. "bad" words. Several factors complicate machine interpretation:  

- **Double Negatives:** "I do not dislike horror movies" → two negatives create a positive meaning.  
- **Intensifiers and Adverbs:** "Sometimes I really hate the show" → "sometimes" softens the intensity of a negative emotion.  
- **Connectives:** Words like "but" or "although" often signal a sentiment flip (e.g., "The film was easy to watch, but I would not recommend it").  
- **Idiomatic Phrases:** Phrases like "second to none" require domain-specific knowledge to be identified as strongly positive.  

### 2. Subjective vs. Objective Text
Before classifying sentiment, a model must distinguish between:  

- **Objective (Factual):** "This phone has a 6-inch display." Neutral; should be filtered out.  
- **Subjective (Opinion-based):** "This phone is stunning." Expresses personal feelings; true target for sentiment analysis.  

### 3. The Role of Emojis
In modern social media, emojis often carry strong emotional signals:  

- **Western Emojis:** Standard keyboard characters (e.g., `:)`).  
- **Eastern Emojis:** Complex Unicode symbols (e.g., `(╯°□°）╯︵ ┻━┻`).  
- **Processing Rule:** Emojis should not be removed as noise; they should be tokenized and mapped to emotional labels.  

### 4. Classification Algorithms
**Lexicon-based:** Uses a dictionary where words are pre-assigned scores (e.g., Excellent = +2, Terrible = -2).  
- **Dictionary-based:** Uses statistical or semantic relationships.  
- **Corpus-based:** Learns sentiment-bearing words automatically from a large domain-specific text.  

**Machine Learning:** Learns from labeled examples. Common models include:  
- **Support Vector Machines (SVM):** Finds a high-dimensional boundary to separate positive and negative classes.  
- **Naive Bayes:** Calculates the probability of a class given the words in a document.  
- **Deep Learning (RNN/LSTM):** Captures long sentences, word order, and context; computationally expensive.  

### 5. Naive Bayes Classifier and Bayes' Theorem
Naive Bayes is "naive" because it assumes every word in a sentence is **independent** of others.  

Bayes’ Theorem:  

$$
P(c|d) = \frac{P(d|c)P(c)}{P(d)}
$$

Where:  
- \(P(c|d)\) → Probability of class \(c\) given document \(d\)  
- \(P(d|c)\) → Probability of document \(d\) given class \(c\)  
- \(P(c)\) → Prior probability of class \(c\)  
- \(P(d)\) → Probability of the document  

The model calculates this for each class (Positive, Negative, Neutral) and assigns the document to the class with the **highest probability**.  

---

## Examples
- **Context Polarity:** "Interest rates are falling" → positive for home loan borrower, negative for an investor on fixed deposits.  
- **Sarcasm:** "Yeah, sure. So smooth. Not one but many [problems]" → words sound positive but convey frustration.  
- **Hybrid Approach:** Lexicon catches obvious words ("happy") while ML models interpret complex sentences with negations ("hardly satisfying").  

---

## Important Notes
- **Sarcasm Detection:** One reason sentiment analysis rarely reaches 100% accuracy; machines cannot hear tone or see facial expressions.  
- **Negation Handling:** Models must look at **bigrams** like "not good" instead of treating "not" and "good" independently.  
- **NLTK (Natural Language Toolkit):** Industry standard for implementing these pipelines in Python.  

---

## Exam-Relevant Points
- Define **Subjectivity Detection** and explain why it is the first step in a sentiment pipeline.  
- Compare **Western vs. Eastern emojis** and their impact on text pre-processing.  
- Explain the "Naive" assumption in **Naive Bayes**: independence of features.  
- Differentiate between **Lexicon-based** and **ML-based** sentiment analysis in terms of context handling.  
- Be prepared to calculate a simple sentiment score using **weighted word values** (e.g., +1 for good, -1 for bad).  
