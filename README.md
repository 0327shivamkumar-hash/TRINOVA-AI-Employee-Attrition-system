
# 🚀 TRINOVA AI - Employee Attrition Prediction System

## 🧠 Project Overview

TRINOVA AI is an AI-powered HR analytics web application designed to predict whether an employee is likely to **leave the organization or stay**. The system uses Machine Learning models trained on HR datasets to provide real-time predictions, risk analysis, and HR recommendations.

This project helps HR departments make **data-driven decisions**, reduce employee turnover, and improve workforce satisfaction.

---

## 🎯 Problem Statement

Employee attrition is a major challenge for organizations, leading to:
- High recruitment cost
- Loss of skilled employees
- Productivity decline
- Knowledge loss

Traditional HR analysis methods are slow and often inaccurate. This project solves the problem using **Machine Learning-based prediction system**.

---

## 💡 Solution

We developed a smart HR analytics system using:

- Machine Learning (Random Forest Classifier)
- Data preprocessing & feature engineering
- Streamlit web application
- Interactive dashboards
- Real-time prediction system

The system provides:
- Attrition probability score
- Risk level classification (Low / Medium / High)
- HR recommendations
- Data visualizations

---

## ⚙️ Features

✔ Single Employee Prediction (Real-time input form)  
✔ Bulk CSV Prediction for HR datasets  
✔ Interactive Dashboard with analytics  
✔ Attrition Risk Meter (Gauge + Score)  
✔ AI-based HR Recommendation Engine  
✔ Downloadable prediction reports  
✔ Beautiful and interactive UI  

---

## 📊 Model Information

- Model Used: Random Forest Classifier  
- Other Models Tested:
  - Logistic Regression  
  - Decision Tree Classifier  
- Final Selected Model: Random Forest (Best Accuracy)

---

## 🏗️ Tech Stack

- Python 🐍  
- Streamlit 🌐  
- Scikit-learn 🤖  
- Pandas 📊  
- NumPy 🔢  
- Plotly 📈  
- Joblib 🔧  

---

## 📁 Project Structure
    TRINOVA-AI/
│
├── app.py                      # Main Streamlit application
├── attrition_model.pkl        # Trained ML model
├── feature_columns.pkl        # Feature list used in training
├── encoders.pkl               # Label encoders
├── WA_Fn-UseC_-HR-Employee-Attrition.csv
├── requirements.txt
└── README.md
   
## 📂 Dataset
IBM HR Analytics Dataset
--- WA_Fn-UseC_-HR-Employee-Attrition.csv

## 👥 Developed By Team ("TRINOVA AI")
- Shivam Kumar Saroj
- Shreya Srivastava
- Raj Pushpakar

---

## 🚀 How to Run
```bash
streamlit run app.py

## 🏆 Final Outcome
A complete AI-powered HR analytics platform that transforms raw employee data into actionable insights using Machine Learning and modern web technologies.