# Big Data Analytics

## Module: Introduction to Big Data
**Source:** Lecture Slides  
**Week:** 1  

---

## Overview

This lecture serves as a comprehensive introduction to the fundamental concepts of **Big Data** and its analytical processes. It defines Big Data through various industry perspectives, including those of **IBM**, **Google Cloud**, and **Gartner**, emphasizing that these datasets surpass the capabilities of traditional management systems.

The curriculum outlines the historical evolution of data storage from early government databases to the modern cloud era.

A significant portion of the material is dedicated to the **6 Vs of Big Data**:

- Volume  
- Velocity  
- Variety  
- Veracity  
- Validity  
- Value  

The lecture also introduces the Big Data analytics workflow, the technological ecosystem, the Apache Hadoop framework (HDFS, MapReduce, YARN), emerging trends like Edge Computing and AI, and the job market for data professionals.

---

# Key Concepts

## Big Data
Extremely large and diverse collections of structured, unstructured, and semi-structured data that grow exponentially and cannot be handled by traditional systems.

## Volume
The sheer quantity of data generated (terabytes, petabytes, zettabytes).

## Velocity
The speed at which data is generated and must be processed, often in real-time.

## Variety
The different forms data takes:
- Structured (tables)
- Semi-structured (JSON/XML)
- Unstructured (text, video, images)

## Veracity
The quality, integrity, and trustworthiness of data.

## Value
Turning data into actionable insights that provide business impact.

## Hadoop Distributed File System (HDFS)
Primary storage system used by Hadoop applications, based on a Master/Slave architecture.

## MapReduce
A programming model for processing vast amounts of data in parallel across clusters.

## YARN (Yet Another Resource Negotiator)
The resource management layer responsible for job scheduling and cluster resource allocation.

---

# Detailed Notes

## Defining Big Data

### IBM
Focuses on massive, complex datasets that traditional systems cannot handle and emphasizes insight discovery.

### Google Cloud
Highlights exponential growth of structured, semi-structured, and unstructured data.

### Gartner
Defines Big Data as high-volume, high-velocity, and high-variety information assets that require innovative and cost-effective processing for enhanced decision-making.

---

# The Evolution of Data

## 1960s–1980s
- Computerized databases  
- Early government datasets  

## 1980s–2000s
- Personal Computer Revolution  
- Internet Explosion  

## Late 1990s–2010s
- Google Revolution  
- Hadoop introduced (2006)  
- Social Media explosion  

## 2009–Present
- Rise of NoSQL  
- Spark Revolution (2014)  
- Cloud Era (2015 onwards)  

---

# The Characteristics (6 Vs) of Big Data

## Volume
Global data expected to reach 149 zettabytes by the end of 2024.

## Velocity
Continuous high-speed data streams; real-time analytics challenge.

## Variety
- Structured (Excel)  
- Semi-structured (JSON/XML)  
- Unstructured (text, images, video)  

## Veracity
Issues include incomplete data, noisy data, and bias.

## Variability
Fluctuating data flows, changing formats, and context dependence.

## Value
Extracting actionable insights and measuring ROI.

---

# Traditional vs Big Data

| Feature | Traditional Data | Big Data |
|----------|------------------|-----------|
| Data Type | Structured (tables, rows, columns) | Structured, semi-structured, unstructured |
| Volume | Gigabytes to Terabytes | Terabytes to Petabytes and beyond |
| Velocity | Moderate speed, batch updates | Real-time, continuous streams |
| Variety | Homogeneous (RDBMS) | Heterogeneous (JSON, logs, multimedia) |

## Challenges of Traditional Databases
- Limited speed  
- Storage constraints  
- High maintenance cost  
- Difficulty handling varied data  

---

# The Big Data Analytics Process

1. Data Selection  
2. Preprocessing & Cleaning  
3. Data Transformation  
4. Analytics  
5. Interpretation & Evaluation  

---

# Hadoop Ecosystem and Technologies

Hadoop is an open-source framework designed for scalability and fault tolerance using low-cost hardware.

## Hadoop Architecture

### HDFS
- NameNode (Master): Manages metadata  
- DataNodes (Slaves): Store actual data  

### MapReduce
- Map(): Filters and sorts data  
- Reduce(): Aggregates results  

### YARN
Splits large jobs and allocates resources (CPU, memory).

### Hadoop Common
Provides shared Java libraries and utilities.

---

# Other Popular Technologies

- Apache Hive  
- Apache Spark  
- Apache Kafka  
- MongoDB  
- Cassandra  

---

# Examples

## Social Media Velocity
- 500 million Tweets per day  
- 900 million photos uploaded to Facebook daily  

## IoT Volume & Variety
5 quintillion bytes of data generated daily.

## Daily Digital Activity (Per Minute)
- 16,000 TikTok videos uploaded  
- 251.1 million emails sent  
- 5.9 million Google searches  

---

# Emerging Trends

## Artificial Intelligence (AI) & Machine Learning (ML)
Deep learning networks enabling machines to perform human-like tasks.

## Edge Computing
Processing data near its source for real-time analytics.

## Serverless & Cloud-Native
Platforms like AWS Lambda and Microsoft Azure.

---

# Exam-Relevant Points

## Definition Comparison
Be able to differentiate between IBM, Gartner, and Google definitions.

## The 6 Vs
Define and provide examples for Volume, Velocity, Variety, Veracity, Validity, and Value.

## Hadoop Components
Understand roles of HDFS (storage), MapReduce (processing), and YARN (resource management).

## Master/Slave Architecture
NameNode = Master  
DataNodes = Slaves  

## Analytical Workflow
Data Selection → Cleaning → Transformation → Analytics → Evaluation  

## Job Roles
- Data Engineer: Builds pipelines  
- Data Scientist: Models and analyzes data  
- Data Architect: Designs systems  
