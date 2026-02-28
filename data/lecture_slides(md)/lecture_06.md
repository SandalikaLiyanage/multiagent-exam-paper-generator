# Apache Spark and Modern Processing Frameworks

## Module: Big Data Processing Frameworks  
**Source:** Lecture Slides  
**Week:** 6  

---

# Overview

This lecture explores **Apache Spark** as a modern big data processing framework and compares it with traditional systems like **MapReduce**.

Key focus areas:

- In-memory computation
- Lazy evaluation
- Fault tolerance
- Distributed architecture (Master-Slave model)
- Spark ecosystem components
- Modern unified analytics platforms (Databricks, Microsoft Fabric)

A real-world case study (ABC Taxi Service) illustrates the practical benefits of unified analytics platforms.

---

# Key Concepts

## Apache Spark
Open-source distributed processing framework for fast batch and stream processing.

## Horizontal Scaling
Adding more nodes to increase system capacity and availability.

## In-Memory Computation
Data is processed in RAM rather than disk, significantly improving speed compared to MapReduce.

## Lazy Evaluation
Transformations are not executed immediately.  
Execution occurs only when an **action** is triggered.

## Driver Program
Main application that runs Spark and creates the SparkContext.

## Worker Node
Cluster node that executes assigned tasks.

## Databricks
Unified analytics platform integrating:
- Apache Spark
- Delta Lake
- MLflow

## Microsoft Fabric
All-in-one enterprise analytics platform covering:
- Data engineering
- Data science
- Real-time analytics
- Business intelligence

---

# Why Apache Spark?

## Vertical vs Horizontal Scaling

### Vertical Scaling (Monolithic Systems)
- Upgrade RAM
- Upgrade CPU cores
- Limited scalability

### Horizontal Scaling (Distributed Systems)
- Add more nodes
- Higher scalability
- Improved availability

Spark uses **horizontal scaling**, making it more efficient for big data.

---

# Core Characteristics of Spark

## 1. Batch and Streaming
Supports:
- Large-scale batch processing
- Real-time data streaming

## 2. Fault Tolerance
Automatically recovers from node failures.

## 3. Partitioning
Data is divided into partitions for parallel execution.

## 4. In-Memory Processing
Reduces disk I/O → Faster than MapReduce.

---

# Spark Architecture

Spark follows a **Master-Slave architecture**.

## Components

### 1. Driver Program
- Contains SparkContext
- Coordinates tasks
- Communicates with Cluster Manager

### 2. Cluster Manager
- Allocates resources
- Manages distributed applications

### 3. Worker Nodes
- Execute tasks
- Store data in Executor Cache

### 4. Executors
- Run tasks
- Store intermediate data in memory

---

# Spark Ecosystem Components

## Spark SQL
Structured data processing using SQL queries.

## MLlib
Machine learning library for predictive modeling.

## Spark Streaming
Processes real-time streaming data.

## GraphX
Graph processing and analysis.

---

# Modern Processing Frameworks

Modern platforms aim to unify analytics workflows.

## Databricks

Includes:
- Delta Lake (reliable storage layer)
- MLflow (ML lifecycle management)
- Support for structured, semi-structured, unstructured, streaming data
- Works across AWS, Azure, Google Cloud

---

## Azure Synapse

- Integrates SQL and Spark
- Enterprise-level security
- Data Lake connectivity

---

## Microsoft Fabric

A complete unified platform including:

- Data Factory (data ingestion)
- OneLake (centralized storage)
- Data Engineering
- Data Warehouse
- Data Science
- Real-Time Intelligence
- Power BI

---

# Example: ABC Taxi Service Case Study

## Before

- Microsoft-based tech stack
- Analytics and ML were separated
- Limited collaboration
- Slower innovation

## After (Using Microsoft Fabric)

- Unified "one-stop shop"
- Engineers and data scientists collaborated
- Real-time ride data analysis
- Demand prediction
- Route optimization
- Improved efficiency
- Enhanced customer experience
- Cost savings

---

# Important Notes

## In-Memory Advantage
Spark is faster than MapReduce because:
- Avoids repeated disk I/O
- Stores intermediate data in memory

## Unified Analytics Trend
Modern platforms reduce fragmentation between:
- BI
- Data Science
- Data Engineering

---

# Exam-Relevant Points

## Scaling Methods
- Vertical Scaling → Monolithic systems
- Horizontal Scaling → Distributed systems

## Spark Architecture Components
Be able to identify:
- Driver Program
- Cluster Manager
- Worker Nodes
- Executors

## Spark Performance
Spark is faster than MapReduce because of **in-memory computation**.

## Microsoft Fabric Services
Know:
- OneLake
- Data Factory
- Power BI
- Data Engineering
- Real-Time Intelligence

## Fault Tolerance
Spark automatically handles node failures — critical in distributed computing.
