# Disease Outbreak Early Warning System

## AI-Powered 48-Hour Outbreak Prediction & Risk Monitoring Platform

An intelligent, real-time health analytics dashboard that predicts potential disease outbreaks up to **48 hours in advance** using anomaly detection, multi-factor risk scoring, and time-series forecasting.

---

## Problem Statement

Traditional outbreak monitoring systems are reactive — they respond **after** cases surge.  
This project builds a **proactive early warning system** that integrates:

- Hospital case data  
- Water contamination reports  
- Time-series forecasting  
- Anomaly detection  
- Geospatial hotspot visualization  

to identify outbreak risks before escalation.

---

## Key Features

### Multi-Source Data Integration
- Synthetic hospital & water quality dataset
- Rolling averages & case growth engineering

### Anomaly Detection
- Isolation Forest model to detect abnormal spikes
- Automatically flags potential outbreak events

### 48-Hour Forecasting
- Prophet-based time-series prediction
- Confidence interval visualization
- Forecast-based alert trigger

### Risk Scoring Engine
Risk score calculated using weighted factors:
- Case growth rate  
- Water contamination level  
- Rolling case trend  
- Anomaly detection signal  

Risk classification:
- 🟢 Low  
- 🟡 Moderate  
- 🟠 High  
- 🔴 Critical  

### Geospatial Heatmap
- District-level outbreak risk visualization
- Hotspot detection using color intensity

### Explainable AI
Transparent decision breakdown including:
- Growth contribution
- Water contamination impact
- Rolling trend influence
- Anomaly detection status

### Real-Time Alert Simulation
- Critical risk alert panel
- Forecast-based warning trigger
- Mock SMS alert simulation

### Export Reports
- Downloadable district-level CSV report

---

## System Architecture
Data Generation
↓
Feature Engineering
↓
Anomaly Detection
↓
Risk Scoring
↓
48-Hour Forecasting
↓
Visualization & Alerts


---

## Tech Stack

| Layer | Technology |
|--------|------------|
| Frontend | Streamlit |
| ML | Scikit-learn (Isolation Forest) |
| Forecasting | Prophet |
| Data Processing | Pandas, NumPy |
| Visualization | Plotly |
| Mapping | Plotly Mapbox |

---

## Installation & Setup

### Clone the Repository
git clone https://github.com/yourusername/outbreak-early-warning-system.git

cd outbreak-early-warning-system

### Create Virtual Environment
python -m venv venv
venv\Scripts\activate # Windows

### Install Dependencies
pip install -r requirements.txt

Or manually:
pip install streamlit pandas numpy scikit-learn prophet plotly


### Run the Application
python -m streamlit run app.py


---

## Hackathon Impact

This system demonstrates:

- Proactive outbreak detection
- AI-driven public health intelligence
- Multi-factor risk modeling
- Real-time monitoring dashboard
- Explainable predictive analytics

Designed to support:
- Government health authorities
- Public health monitoring teams
- Emergency response systems

---

## Future Enhancements

- Real hospital & IoT API integration
- Live water sensor ingestion
- SMS/Email API alerts
- Cloud deployment
- LSTM-based advanced forecasting
- Multi-region scalability

---

## Team

Developed during a 54-hour hackathon challenge.

---

## Vision

> Transforming healthcare response from reactive monitoring to proactive prevention.




