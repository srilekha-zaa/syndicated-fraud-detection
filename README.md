# Deep Graph Network Analytics for Syndicated Fraud Detection

## Project Overview

This project aims to identify coordinated fraudulent activities by analysing relationships between entities involved in financial transactions.

Traditional rule-based fraud detection systems may fail to identify complex fraud networks involving multiple accounts. This project explores graph-based analytics to discover suspicious transaction patterns, connected communities, and potential fraud clusters.

## Objectives

- Construct a transaction graph using sender and receiver relationships.
- Analyse network structure using graph centrality measures.
- Identify suspicious communities using community detection algorithms.
- Generate graph-based features and embeddings.
- Support fraud risk analysis through machine learning.

## Technology Stack

- **Programming:** Python
- **Data Processing:** Pandas, NumPy
- **Graph Analytics:** NetworkX
- **Graph Database:** Neo4j
- **Machine Learning:** Scikit-learn, XGBoost
- **Visualization:** Streamlit, Plotly

## Dataset

**PaySim – Mobile Money Transactions**

The dataset contains synthetic mobile money transactions, including transaction types, amounts, sender and receiver identifiers, and fraud labels.

The raw dataset is stored locally and excluded from Git version control.

## Project Structure

```text
syndicated-fraud-detection/
├── data/
│   ├── raw/
│   ├── processed/
│   └── sample/
├── database/
│   └── neo4j/
├── docs/
├── reports/
├── src/
│   └── data_engineering/
├── tests/
├── .gitignore
└── README.md
```

## Development Team

Four-member collaborative project.

## Project Status

Initial project setup and dataset acquisition completed. Data engineering and graph construction are the next development stages.