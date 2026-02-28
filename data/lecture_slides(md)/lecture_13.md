# Social Network Analysis (SNA) – Big Data Analytics Recap

## Module: Big Data Analytics  
**Source:** Lecture Slides  
**Week:** 13

---

# Overview

Social Network Analysis (SNA) is a **multidisciplinary research method** used to study social structures through relationships between entities.

Unlike traditional statistics (which focus on attributes of individuals), SNA focuses on:

- **Ties (relationships)**
- **Connections between entities**
- **Network structure**

### Evolution:
- **Then:** Small, visually inspectable networks
- **Now:** Massive networks (billions of nodes) requiring algorithms and computational modeling

SNA integrates:
- Graph theory
- Mathematics
- Computer science
- Big data analytics

---

# Key Concepts

## Network (Graph)
A collection of interconnected entities.

## Node (Vertex / Actor)
An individual entity in a network:
- Person
- Computer
- Webpage
- Protein

## Edge (Tie / Relationship)
Connection between nodes representing a relationship.

## Sociogram
Visual representation of a social network graph.

## Centrality
Measure of importance, influence, or leadership of a node.

---

# The Evolution of Networks

## Networks "Then"
- Small datasets
- Studied via visual inspection
- Examples:
  - Highway maps
  - Local HIV transmission networks

## Networks "Now"
- Internet-scale systems
- Social media platforms
- Gene regulatory networks
- Billions of nodes
- Require computational analysis

---

# Basic Structural Concepts

## Directed Edges (Digraph)
Relationships with direction:
- Example: Twitter follow

### Indegree
Number of incoming ties.

### Outdegree
Number of outgoing ties.

## Undirected Edges
Mutual relationships:
- Example: Facebook friendship

---

# Centrality Measures

## 1. Degree Centrality
Counts direct connections.
- Identifies the most connected node.

## 2. Betweenness Centrality
Measures how often a node lies on shortest paths between others.
- Identifies **gatekeepers**
- Controls information flow

## 3. Closeness Centrality
Inverse of the total distance to all other nodes.
- Measures how quickly a node can reach others.

---

# Clustering and Connectedness

## Clustering Coefficient (CC)

Measures how interconnected a node’s neighbors are.

\[
CC(V) = \frac{2N_V}{D_V(D_V - 1)}
\]

Where:
- \( N_V \) = number of connections among neighbors
- \( D_V \) = degree of node V

### High CC
- Tightly-knit communities

### Low CC
- Fragmented or dispersed network

## Clique
Subset where every node connects to every other node.

---

# Types of Social Networks

## Homogeneous Networks
Nodes are similar in type.
- Example: Skype users

## Heterogeneous Networks
Different types of nodes.
- Example: Users + Photos + Comments + Videos

## Multiplex Networks
Multiple types of relationships between same entities.
- Example: Same people interacting on multiple platforms

---

# Data Collection and Analysis Pipeline

## 1. Raw Data
Collected from:
- Surveys
- Interviews
- Logs
- Archives

## 2. Data Cleaning (Pandas / Edgelist)
- Correct names
- Remove duplicates
- Prepare edge list

## 3. Network Construction (NetworkX)
- Build graph
- Compute centrality
- Perform structural analysis

## Common Software
- Gephi
- Cytoscape
- UCINET
- Pajek

---

# Applications

## Public Health
- Disease transmission modeling
- Identifying super-spreaders

## Marketing
- Influencer identification

## Security
- Criminal / terrorist network analysis

## Sociology
- Group clustering (e.g., by grade or race)

---

# Challenges in SNA

## Privacy & Ethics
- Requires personal data
- Consent issues

## Data Quality
- Missing data
- Measurement errors
- Outliers

## Complexity
- Networks are dynamic

## Generalization
- Hard to infer whole population from sample

---

# Exam-Relevant Points

## Definitions
- Node (Actor) vs. Edge (Tie)

## Centrality Comparisons
- High Betweenness + Low Degree = bridge between clusters

## Clustering Coefficient Formula
\[
CC(V) = \frac{2N_V}{D_V(D_V - 1)}
\]

## Network Types
- Homogeneous vs. Heterogeneous
- Multiplex networks
