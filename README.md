# Financial Crime Detection & Monitoring Platform

An end-to-end Anti-Money Laundering (AML) monitoring platform built using Python, PostgreSQL, Machine Learning, and Graph Analytics.

The system simulates financial transactions, applies AML monitoring rules, detects anomalous behavior using Isolation Forest, performs graph-based risk analysis, prioritizes suspicious alerts, and presents findings through an interactive Streamlit dashboard.

---

## Architecture

![Architecture](docs/architecture.png)

---

## Project Overview

This project demonstrates how modern financial institutions can detect suspicious activities through a combination of:

* Rule-based monitoring
* Statistical anomaly detection
* Graph analytics
* Risk scoring
* Alert prioritization
* Investigation workflows

The platform processes synthetic customer and transaction data to identify potentially suspicious financial behavior.

---

## Key Features

### AML Monitoring Rules

* Large transaction detection
* High-frequency transaction detection
* Structuring (smurfing) detection
* Customer risk profiling

### Machine Learning

* Isolation Forest anomaly detection
* Unsupervised suspicious activity identification
* Anomaly scoring

### Graph Analytics

* Network construction using transaction relationships
* Degree centrality analysis
* Mule account detection
* Risk propagation across connected entities

### Alert Management

* Risk scoring
* Alert prioritization
* Investigation case generation

### Monitoring & Reporting

* Streamlit dashboard
* Executive reporting
* Data quality checks
* Audit trail logging

---

## Technology Stack

| Component        | Technology    |
| ---------------- | ------------- |
| Language         | Python        |
| Database         | PostgreSQL    |
| Analytics        | Pandas, NumPy |
| Machine Learning | Scikit-Learn  |
| Graph Analytics  | NetworkX      |
| ORM              | SQLAlchemy    |
| Dashboard        | Streamlit     |
| Testing          | Pytest        |
| Containerization | Docker        |

---

## Screenshots


![Dashboard](docs/screenshots/dashboard.png)


![](docs/screenshots/newplot.png)


![](docs/screenshots/table.png)

---

## Project Structure

```text
financial-crime-monitoring/
│
├── data/
├── docs/
├── logs/
├── src/
├── tests/
│
├── Dockerfile
├── requirements.txt
├── README.md
└── .github/
```

---

## Running The Project

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Pipeline

```bash
python src/pipeline.py
```

### Launch Dashboard

```bash
streamlit run src/monitoring_dashboard.py
```

### Run Tests

```bash
pytest -v
```

---

## Results

The platform demonstrates:

* End-to-end AML monitoring workflow
* SQL-based compliance monitoring
* Machine learning anomaly detection
* Graph-based financial crime analytics
* Alert prioritization and investigation support

---

## Future Enhancements

* Real-time transaction streaming
* LLM-assisted alert explanations
* Advanced network risk models
* Model monitoring and drift detection
* Cloud deployment

---

## Resume Project Summary

Designed and developed an end-to-end Anti-Money Laundering (AML) monitoring platform using PostgreSQL, SQL, Python, Isolation Forest anomaly detection, graph analytics, risk scoring, alert prioritization, Streamlit dashboards, audit trails, CI/CD pipelines, and Dockerized workflows to identify suspicious activity across large-scale financial transaction datasets.
