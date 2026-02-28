# Topic: Apache Spark and Unified Big Data Platforms
# Module: Big Data Analytics
# Source: Lecture Transcription
# Week: 6

---

## Overview

This lecture explores **Apache Spark** as a modern alternative to Hadoop's MapReduce for high-performance big data analytics. It explains Spark’s architecture, ecosystem, and its role as the processing engine in unified industrial platforms such as **Databricks** and **Microsoft Fabric**.

The lecture also discusses the evolution from traditional **Data Warehouses** to modern **Lakehouse architectures**, including a practical understanding of Microsoft Fabric and OneLake.

---

## Key Concepts

- **Distributed Computing** – Splitting tasks across multiple machines (nodes) to process data in parallel.
- **In-Memory Processing** – Storing intermediate data in RAM instead of disk to accelerate computation.
- **Cluster Architecture** – A master-slave topology including Driver, Cluster Manager, and Worker Nodes.
- **Lakehouse Architecture** – Combines the reliability of data warehouses with the flexibility of data lakes.
- **Microsoft Fabric** – Unified SaaS platform for data engineering, data science, and BI.
- **Delta Lake** – Storage layer enabling ACID transactions on data lakes.
- **RDD (Resilient Distributed Dataset)** – Fault-tolerant distributed data structure in Spark.

---

## Detailed Explanation

### 1. The Need for Distributed Computing

Modern systems process billions of transactions (e.g., social media, IoT). A single machine cannot handle this scale efficiently.

Two scaling approaches:

- **Vertical Scaling (Monolithic Scaling)**  
  Adding more RAM/CPU to one machine.

- **Horizontal Scaling**  
  Adding more machines to form a cluster.

Distributed frameworks like Apache Spark enable horizontal scaling, improving performance and reliability.

---

### 2. Apache Spark vs. Hadoop MapReduce

| Feature | Hadoop MapReduce | Apache Spark |
|----------|------------------|--------------|
| Storage | Disk-based | In-memory (RAM-based) |
| Speed | Slower for iterative workloads | Up to 100x faster for certain tasks |
| Processing Type | Batch only | Batch + Streaming + ML |
| Iterative Tasks | Inefficient | Highly efficient |

**Key Difference:**  
Hadoop writes intermediate results to disk after every stage.  
Spark keeps data in memory, reducing disk I/O and accelerating iterative algorithms like machine learning.

---

### 3. Spark Architecture: Master-Slave Topology

Spark operates on a cluster consisting of:

#### Cluster Manager
- Allocates resources
- Assigns worker nodes to applications

#### Driver Node (Master)
- Breaks application into tasks
- Schedules tasks
- Coordinates execution
- Collects results

#### Worker Nodes (Executors)
- Perform actual computation
- Store data partitions
- Return results to Driver

Workflow:
1. User submits application.
2. Driver requests resources from Cluster Manager.
3. Cluster Manager allocates workers.
4. Driver distributes tasks.
5. Workers process data and return results.

---

### 4. The Spark Ecosystem

Spark includes multiple modules:

- **Spark Core**  
  Task scheduling and memory management.

- **Spark SQL**  
  Structured data processing using SQL or DataFrames.

- **Spark Streaming**  
  Real-time stream processing.

- **MLlib**  
  Distributed machine learning library (classification, regression, clustering).

- **GraphX**  
  Graph processing (e.g., social networks).

---

### 5. Evolution of Data Architectures

#### Data Warehouse
- Structured data only
- Used for BI and reporting
- High performance but limited flexibility

#### Data Lake
- Stores structured and unstructured data
- Flexible but lacks governance
- Can degrade into a "data swamp"

#### Lakehouse Architecture
- Combines advantages of both
- Uses **Delta Lake**
- Supports ACID transactions
- Provides schema enforcement

---

## ACID Transactions (Delta Lake)

- **Atomicity** – Transactions are all-or-nothing.
- **Consistency** – Data remains valid after transactions.
- **Isolation** – Concurrent transactions do not interfere.
- **Durability** – Committed data persists even after failure.

---

## Unified Industrial Platforms

### Databricks
- Cloud-independent
- Built around Spark and Delta Lake
- Optimized for distributed analytics

### Microsoft Fabric

Unified SaaS platform integrating:

- **OneLake** – Centralized storage (open Delta format)
- **Data Factory** – Data ingestion
- **Synapse** – Data engineering & data science
- **Power BI** – Visualization

OneLake acts as a centralized repository accessible across services.

---

## Examples

- **Netflix**  
  Uses Spark MLlib for real-time recommendation systems.

- **Uber**  
  Uses Spark Streaming for real-time demand prediction and route optimization.

- **Taxi Service Case Study**  
  Transition to Microsoft Fabric unified data engineering and data science teams, reducing duplication and operational cost.

---

## Important Notes

- Spark provides fault tolerance using **RDD lineage**.
- In-memory processing significantly benefits iterative algorithms.
- Delta Lake enables reliable data engineering on data lakes.
- Unified platforms reduce tool fragmentation.

---

## Exam-Relevant Points

- Compare Spark and Hadoop (disk vs memory).
- Explain Driver, Cluster Manager, and Worker roles.
- Define ACID in context of Delta Lake.
- Explain Lakehouse architecture.
- Identify Spark ecosystem modules and their use cases.
- Define horizontal vs vertical scaling.
- Explain fault tolerance using RDD.

---
