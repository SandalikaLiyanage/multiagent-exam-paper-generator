# Topic: Introduction to Big Data and Hadoop Framework
## Module: Big Data Analytics
**Source:** Lecture Transcription  
**Week:** 1

---

## Overview

This lecture provides a comprehensive introduction to Big Data, contrasting it with traditional data management systems. It covers:

- Fundamental definitions of Big Data  
- The **6 Vs** that characterize Big Data  
- Historical evolution of data analytics (1970–Present)  
- The Hadoop ecosystem:
  - **HDFS** for storage
  - **MapReduce** for processing  
- Emerging trends such as **Edge Computing** and **AI integration**

---

## Key Concepts

- **The 6 Vs of Big Data:**  
  Volume, Velocity, Variety, Veracity, Value, Variability

- **Data Types:**  
  Structured, Semi-Structured, Unstructured

- **Hadoop Ecosystem:**  
  Distributed storage (HDFS) and distributed processing (MapReduce)

- **HDFS Architecture:**  
  Master–Slave topology with NameNode and DataNodes

- **MapReduce Workflow:**  
  Mapping and Reducing using Key–Value pairs

- **Edge Computing:**  
  Processing data near its source instead of a centralized cloud

---

## Detailed Explanation

### 1. Defining Big Data

Big Data refers to massive and complex datasets that traditional data management systems (e.g., RDBMS) cannot efficiently handle.

It involves three major shifts:

- **Scale:** From small datasets to exponentially growing volumes  
- **Complexity:** Multiple data formats (structured vs. unstructured)  
- **Processing:** Specialized distributed frameworks instead of single-machine tools  

---

### 2. Characteristics: The 6 Vs

- **Volume:**  
  Massive quantities of data (e.g., millions of emails and YouTube videos per minute)

- **Velocity:**  
  Speed of data generation and processing (e.g., real-time health monitoring)

- **Variety:**  
  - **Structured:** Tables (SQL databases, Excel)  
  - **Semi-Structured:** XML, JSON, CSV  
  - **Unstructured:** Video, audio, social media posts  

- **Veracity:**  
  Data quality, accuracy, and reliability

- **Value:**  
  Extracting meaningful insights from data

- **Variability:**  
  Inconsistent data flow with peaks and drops

---

### 3. Historical Phases of Big Data

- **Phase 1.0 (1970–2000):**  
  DBMS and data warehousing

- **Phase 2.0 (2000–2010):**  
  Web-based data (Amazon, eBay, search engines)

- **Phase 3.0 (2010–Present):**  
  Mobile, sensor data, Deep Learning, and advanced analytics

---

## 4. The Hadoop Framework

Hadoop is an open-source framework for distributed storage and processing of large datasets.

### HDFS (Hadoop Distributed File System)

HDFS follows a **Master–Slave architecture**:

- **NameNode (Master):**
  - Manages metadata
  - Tracks file locations
  - Directs client requests

- **DataNode (Slave):**
  - Stores actual data blocks
  - Handles read/write operations

**Data Replication:**
- Default block size: **128 MB**
- Default replication factor: **3**
- Blocks are stored across different racks for fault tolerance

---

### MapReduce (Processing Layer)

MapReduce operates in two stages:

- **Map Phase:**  
  Splits input data and converts it into Key–Value pairs

- **Reduce Phase:**  
  Aggregates intermediate results to generate final output  
  *(e.g., word frequency count)*

---

## Examples

- **Internet Activity:**  
  231.4 million emails and 5.2 million YouTube videos per minute (Volume)

- **Healthcare:**  
  Wearable devices detecting heart issues in real time (Velocity)

- **Finance:**  
  AI-driven fraud detection in real-time transactions

- **Edge Computing:**  
  Traffic cameras processing license plates locally

---

## Important Notes

- **Fault Tolerance:**  
  Hadoop automatically recovers from hardware failures via replication

- **Traditional vs Big Data Systems:**  
  - Traditional DBs → Structured, historical data  
  - Big Data systems → High volume, velocity, variety at lower cost

- **Hadoop Ecosystem Tools:**
  - **Hive:** SQL-like querying
  - **Pig:** High-level data analysis language
  - **HBase:** NoSQL database for real-time access

---

## Exam-Relevant Points

- **Distinctions:**  
  Structured vs Semi-Structured vs Unstructured data

- **Architecture:**  
  NameNode vs DataNode roles

- **Calculations:**  
  File splitting (e.g., 400 MB → 128 MB blocks) and replication storage cost

- **Comparison:**  
  Why traditional RDBMS fail for Big Data  
  *(scalability, data variety, processing speed)*

- **MapReduce Logic:**  
  Trace a simple Word Count workflow
