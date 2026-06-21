# 🚚 SupplyShield AI - BY LOVNEESH AGRAWAL

## Intelligent Supply Chain Risk Management System

SupplyShield AI is a Machine Learning-powered supply chain analytics platform that helps organizations identify operational risks and make proactive decisions.

The system predicts:

* 🏭 Supplier Risk
* 📦 Inventory Risk
* 🚚 Shipment Delay Risk

and provides analytics dashboards for supply chain monitoring and decision support.

---

# 📌 Problem Statement

Modern supply chains face challenges such as supplier failures, inventory shortages, shipment delays, and operational inefficiencies.

Traditional monitoring systems are often reactive, identifying problems only after they have impacted business operations.

SupplyShield AI aims to provide a predictive approach by analyzing supply chain data and generating risk assessments before issues become critical.

---

# 🎯 Objectives

* Predict supplier risk levels.
* Detect inventory shortage risks.
* Identify potential shipment delay risks.
* Provide business insights through an interactive dashboard.
* Support data-driven supply chain decision making.

---

# 📊 Dataset

The project uses a Fashion & Beauty Supply Chain dataset containing:

* Product Type
* SKU
* Price
* Availability
* Number of Products Sold
* Revenue Generated
* Stock Levels
* Lead Times
* Order Quantities
* Shipping Times
* Shipping Costs
* Supplier Name
* Production Volumes
* Manufacturing Costs
* Inspection Results
* Defect Rates
* Transportation Modes
* Routes

---

# 🤖 Machine Learning Modules

## 1. Supplier Risk Prediction

### Objective

Classify suppliers into:

* High Risk
* Medium Risk
* Low Risk

### Features Used

* Lead Time
* Defect Rates
* Shipping Costs
* Manufacturing Costs
* Production Volumes
* Stock Levels
* Order Quantities

### Algorithm

* Random Forest Classifier

### Accuracy

**70%**

---

## 2. Inventory Risk Prediction

### Objective

Predict inventory shortage risk.

### Features Used

* Lead Times
* Order Quantities
* Availability

### Algorithm

* Random Forest Classifier

### Accuracy

**65%**

---

## 3. Shipment Delay Prediction

### Objective

Predict shipment delay risk.

### Features Used

* Lead Times
* Shipping Costs
* Transportation Modes
* Routes

### Algorithm

* Random Forest Classifier

### Accuracy

**40%**

### Note

The dataset did not contain an actual delay target variable. Therefore, a proxy Delay Risk variable was engineered using shipping time information.

---

# 📈 Dashboard Features

## Home Dashboard

* Project Overview
* KPI Cards
* System Architecture
* Supply Chain Health Insights

## Prediction Modules

### Supplier Risk Prediction

Interactive form-based risk prediction.

### Inventory Risk Prediction

Inventory shortage risk assessment.

### Shipment Delay Prediction

Delay risk estimation.

## Analytics Modules

### Supplier Analytics

* Supplier Distribution
* Inspection Results
* Defect Rate Analysis

### Inventory Analytics

* Stock Level Distribution
* Demand Analysis
* Revenue Analysis

### Shipment Analytics

* Transportation Modes
* Route Analysis
* Shipping Cost Analysis
* Lead Time Analysis

## Business Insights

* Key Findings
* Risk Recommendations
* Operational Insights

---

# 🏗️ System Architecture

Supply Chain Dataset

↓

Data Cleaning & Preprocessing

↓

Feature Engineering

↓

Risk Label Generation

↓

Machine Learning Models

• Supplier Risk Model

• Inventory Risk Model

• Shipment Delay Model

↓

Model Export (.pkl)

↓

Streamlit Dashboard

↓

Business Decision Support

---

# 🛠️ Tech Stack

## Programming Language

* Python

## Machine Learning

* Scikit-Learn
* Random Forest

## Data Analysis

* Pandas
* NumPy

## Visualization

* Plotly
* Matplotlib
* Seaborn

## Dashboard

* Streamlit

## Model Persistence

* Joblib

---

# 📂 Project Structure

SupplyShieldAI/

├── dashboard/

│ └── app.py

│

├── models/

│ ├── supplier_risk_model.pkl

│ ├── inventory_risk_model.pkl

│ └── shipment_delay_model.pkl

│

├── data/

│ └── supply_chain_data.csv

│

├── notebooks/

│ └── SupplyShieldAI.ipynb

│

├── assets/

│ ├── home.png

│ ├── supplier_risk.png

│ ├── inventory_risk.png

│ └── shipment_delay.png

│

├── requirements.txt

└── README.md

---

# 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/LOVNEESHAG/SupplyShieldAI.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run Streamlit:

```bash
streamlit run dashboard/app.py
```

---

# 🔮 Future Improvements

* XGBoost and LightGBM models
* Explainable AI (SHAP)
* Real-time data integration
* Supply chain digital twin simulation
* Automated recommendation engine
* Cloud deployment

---

# 👨‍💻 Author

Lovneesh Agrawal

B.Tech Computer Science Engineering

JECRC Foundation
