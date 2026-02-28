# Topic: Social Network Analysis (SNA) and Data Visualization

**Module:** Big Data Analytics  
**Source:** Lecture Transcription  
**Week:** Unknown (Final Lectures)  

---

## Overview

This lecture concludes the course by covering two major pillars of modern data analytics:

- **Social Network Analysis (SNA)**
- **Data Visualization**

SNA provides a scientific framework for studying **relationships and influence patterns** within complex systems using Graph Theory.

Data Visualization acts as the **bridge between technical analysis and decision-making**, ensuring complex insights are communicated effectively to stakeholders through human-centered design.

---

# 1. Social Network Analysis (SNA)

SNA shifts focus from individual attributes to the **relationships (ties)** between entities.

It uses **Graph Theory** to model real-world systems.

---

## Key Terminology

- **Nodes (Actors/Entities):** Objects in a network  
  (e.g., people, companies, protein molecules)

- **Edges (Links):** Connections between nodes representing interactions

- **Ties:** Nature of relationships  
  - Formal / Informal  
  - Strong / Weak  
  - Directed / Undirected  

- **Sociogram:** Visual graph representation of a social network

---

## Centrality Measures (Who is Important?)

Centrality quantifies the influence or importance of a node based on its position.

### 1. Degree Centrality
- Measures popularity based on number of direct connections.
- In directed networks:
  - **In-degree:** Number of incoming links (followers)
  - **Out-degree:** Number of outgoing links (following)

### 2. Betweenness Centrality
- Identifies **brokers** or **gatekeepers**.
- Nodes that lie on shortest paths between other nodes.
- Removing these nodes can fragment the network.

### 3. Closeness Centrality
- Measures how quickly a node can reach all others.
- Ideal for:
  - Emergency coordinators
  - Information spreaders

---

## Clustering Coefficient

Measures how tightly connected a node’s neighbors are.

**Key Question:**  
Are your friends also friends with each other?

**Range:**
- 0 → Fragmented / Star network
- 1 → Fully connected clique

- High clustering → High trust and shared beliefs  
  (e.g., families, close friend groups)

---

# 2. Data Visualization

Visualization converts complex datasets into simple visual formats.

It should pass the **"Elephant Test"** → Instant understanding without long explanation.

---

## Best Practices for Effective Visualization

### 1. Have a Clear Goal
Every chart must answer a specific business question.

### 2. Clutter Audit
Remove visual noise:
- Excess gridlines
- 3D effects
- Unnecessary legends

### 3. Color Strategy
- Use color meaningfully (Red = loss, Green = growth).
- Ensure accessibility for color-blind viewers.

### 4. Proper Labeling
- Descriptive titles and axes.
- Example:
  - ❌ "Sales"
  - ✅ "Monthly Sales Growth 2022"

---

## Choosing the Right Chart Type

| Objective | Recommended Chart |
|------------|-------------------|
| Comparison | Bar Charts, Column Charts |
| Trends Over Time | Line Charts, Area Charts |
| Distribution | Histograms, Box Plots |
| Relationship / Correlation | Scatter Plots, Bubble Charts |
| Composition (Part-to-Whole) | Pie Charts, Tree Maps, Stacked Bars |

---

# 3. Industrial Tools and Trends

## Tool Categories

### Platforms (GUI-based)
- Tableau
- Microsoft Power BI (Industry Leader)
- Google Looker Studio

Best for repeatable business dashboards.

### Libraries (Code-based)

**Python:**
- Matplotlib
- Seaborn (static)
- Plotly (interactive)
- NetworkX (SNA)

**R:**
- ggplot2 (statistical quality)

**JavaScript:**
- D3.js (custom interactive web stories)

---

## Future Trends

- **AI-Powered Visualization:** Automated chart selection and natural language explanations (e.g., Copilot in Power BI).
- **Digital Twins:** Real-time virtual replicas of factories or cities.
- **Mobile Optimization:** Vertical, thumb-friendly designs for smartphones.

---

# Examples

- **Public Health:** Using SNA to map COVID-19 spread and identify high-risk clusters.
- **Marketing:** Identifying social media influencers using Degree Centrality.
- **Corporate Analysis:** Line chart showing rising sales but falling profit → reveals operational inefficiency.
- **Case Study:** School network colored by Race vs. Grade Level showing **Homophily** (tendency to bond with similar others).

---

# Important Notes

- **Garbage In, Garbage Out (GIGO):** Poor data cannot produce meaningful visualizations.
- **Privacy & Ethics:** SNA often uses sensitive interaction data → consent and legal compliance required.
- **Fundamentals First:** Tools evolve, but mathematical and design principles remain constant.

---

# Exam-Relevant Points

- Calculate:
  - Degree Centrality
  - Betweenness Centrality
  - Closeness Centrality  
  (for a small network diagram)

- Clustering Coefficient Formula:

$$
CC = \frac{N}{\frac{D(D-1)}{2}}
$$

Where:
- \(N\) = Number of actual connections among neighbors  
- \(D\) = Degree of the node  

- Justify chart selection  
  (e.g., why a Box Plot is better than a Histogram for detecting outliers)

- Recall the **Five Core MLR Assumptions** and link them to visual detection methods  
  (e.g., Scatter Plot for checking linearity).
