# ============================================================
# TRINOVA AI
# EMPLOYEE ATTRITION PREDICTION SYSTEM
# FINAL CLEAN STREAMLIT APP (FIXED VERSION)
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.express as px
import plotly.graph_objects as go
import time 

# ============================================================
# CONFIG
# ============================================================

st.set_page_config(
    page_title="TRINOVA AI",
    page_icon="📊",
    layout="wide"
)
st.markdown("""
<style>

.main {
    background-color: #0f172a;
}

h1, h2, h3 {
    color: white;
}

[data-testid="stMetric"] {
    background: #1e293b;
    padding: 20px;
    border-radius: 18px;
    box-shadow: 0px 0px 15px rgba(255,255,255,0.08);
}

.stButton > button {
    width: 100%;
    border-radius: 15px;
    height: 55px;
    font-size: 18px;
    font-weight: bold;
}

div[data-testid="stSidebar"] {
    background-color: #111827;
}

</style>
""", unsafe_allow_html=True)

# ============================================================
# LOAD MODELS + ENCODERS
# ============================================================

model = joblib.load("attrition_model.pkl")
features = joblib.load("feature_columns.pkl")
encoders = joblib.load("encoders.pkl")   # ⭐ IMPORTANT FIX

# ============================================================
# SIDEBAR NAVIGATION (ONLY ONCE)
# ============================================================

page = st.sidebar.radio(
    "📌 Navigation",
    [
        "🏠 Home",
        "📊 Dashboard",
        "👤 Single Prediction",
        "📁 Bulk Prediction",
        "ℹ️ About Project"
    ]
)

# ============================================================
# HOME PAGE
# ============================================================

if page == "🏠 Home":
    st.markdown("""
<div style="
padding:25px;
border-radius:20px;
background:linear-gradient(135deg,#2563eb,#7c3aed);
text-align:center;
color:white;
">
<h1>🚀 TRINOVA AI</h1>
<h3>Employee Attrition Prediction System</h3>
<p>AI Powered HR Analytics Platform</p>
</div>
""", unsafe_allow_html=True)

    st.title("📊 TRINOVA AI - Employee Attrition System")

    st.markdown("---")

    st.markdown("""
    ### 🔥 AI Powered HR Analytics System

    Predict employee attrition using Machine Learning.

    ✔ Single Prediction  
    ✔ Bulk CSV Prediction  
    ✔ Analytics Dashboard  
    ✔ HR Insights  
    """)

    col1, col2, col3 = st.columns(3)

    col1.metric("Model", "Random Forest")
    col2.metric("Type", "Classification")
    col3.metric("Status", "Active")

# ============================================================
# DASHBOARD
# ============================================================

elif page == "📊 Dashboard":

    st.title("📊 Analytics Dashboard")

    df = pd.read_csv("WA_Fn-UseC_-HR-Employee-Attrition.csv")

    st.markdown("---")

    total = len(df)
    leave = len(df[df["Attrition"] == "Yes"])

    col1, col2,col3 = st.columns(3)

    col1.metric("Total Employees", total)
    col2.metric("Attrition Count", leave)
    col3.metric("Model Accuracy", "89%")

    st.markdown("---")

    fig1 = px.pie(df, names="Attrition", title="Attrition Distribution")
    st.plotly_chart(fig1, use_container_width=True)

    fig2 = px.histogram(df, x="Department", color="Attrition", barmode="group")
    st.plotly_chart(fig2, use_container_width=True)

    fig3 = px.histogram(df, x="OverTime", color="Attrition", barmode="group")
    st.plotly_chart(fig3, use_container_width=True)
# ============================================================
# SINGLE PREDICTION
# ============================================================

elif page == "👤 Single Prediction":

    st.title("👤 Single Employee Prediction")

    input_data = pd.DataFrame(
        np.zeros((1, len(features))),
        columns=features
    )

    col1, col2 = st.columns(2)

    with col1:
        age = st.number_input("Age", 18, 60, 30)
        income = st.number_input(
            "Monthly Income",
            1000,
            100000,
            5000
        )

        overtime = st.selectbox(
            "OverTime",
            ["No", "Yes"]
        )

    with col2:
        job_level = st.selectbox(
            "Job Level",
            [1, 2, 3, 4, 5]
        )

        years_company = st.number_input(
            "Years At Company",
            0,
            40,
            3
        )

    # Fill Features

    if "Age" in features:
        input_data["Age"] = age

    if "MonthlyIncome" in features:
        input_data["MonthlyIncome"] = income

    if "JobLevel" in features:
        input_data["JobLevel"] = job_level

    if "YearsAtCompany" in features:
        input_data["YearsAtCompany"] = years_company

    if "OverTime" in features:

        try:
            input_data["OverTime"] = (
                encoders["OverTime"]
                .transform([overtime])[0]
            )

        except:
            input_data["OverTime"] = (
                1 if overtime == "Yes" else 0
            )

    if st.button("🔍 Predict Employee Attrition"):

        try:

            with st.spinner(
                "🔍 AI is analyzing employee data..."
            ):
                time.sleep(2)

            prediction = model.predict(
                input_data
            )[0]

            probability = model.predict_proba(
                input_data
            )[0][1]

            st.markdown("---")

            # Prediction Result

            if prediction == 1:

                st.snow()

                st.error(
                    f"⚠️ Employee Likely To Leave ({probability*100:.2f}%)"
                )

            else:

                st.balloons()

                st.success(
                    f"✅ Employee Likely To Stay ({(1-probability)*100:.2f}%)"
                )
            

            # Risk Meter

            st.subheader("🎯 Attrition Risk Score")

            progress = st.progress(0)

            for i in range(
                int(probability * 100) + 1
            ):
                progress.progress(i)

            st.metric(
                "Risk Percentage",
                f"{probability*100:.2f}%"
            )

            # Gauge Chart

            fig = go.Figure(
                go.Indicator(
                    mode="gauge+number",
                    value=probability * 100,
                    title={
                        'text':
                        "Attrition Risk Meter"
                    },
                    gauge={
                        'axis': {
                            'range': [0, 100]
                        }
                    }
                )
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            # Pie Chart

            chart_df = pd.DataFrame({
                "Status": [
                    "Risk",
                    "Retention"
                ],
                "Value": [
                    probability * 100,
                    (1 - probability) * 100
                ]
            })

            fig2 = px.pie(
                chart_df,
                names="Status",
                values="Value",
                title="Attrition Risk Analysis"
            )

            st.plotly_chart(
                fig2,
                use_container_width=True
            )
            # ============================================================
            # HR RECOMMENDATION ENGINE
            # ============================================================

            st.markdown("---")
            st.subheader("🤖 AI HR Recommendation Engine")

            if probability >= 0.80:

                st.error("🔴 Critical Attrition Risk")

                st.markdown("""
                ### Immediate Actions Required

                ✅ Urgent Salary Review
                ✅ One-to-One Manager Meeting
                ✅ Career Growth Discussion
                ✅ Retention Bonus Consideration
                ✅ Work-Life Balance Assessment
                ✅ Employee Engagement Program
                ✅ Reduce Excessive Workload

                ⚠️ High probability of resignation if no action is taken.
                """)

            elif probability >= 0.60:

                st.warning("🟠 High Attrition Risk")

                st.markdown("""
                ### Recommended HR Actions

                ✅ Conduct Employee Feedback Session
                ✅ Review Promotion Opportunities
                ✅ Skill Development Programs
                ✅ Improve Team Collaboration
                ✅ Recognize Employee Contributions
                ✅ Monitor Satisfaction Levels
                """)

            elif probability >= 0.40:

                st.info("🟡 Medium Attrition Risk")

                st.markdown("""
                ### Preventive Actions

                ✅ Regular Performance Discussions
                ✅ Employee Recognition Programs
                ✅ Career Development Planning
                ✅ Training & Upskilling Opportunities
                ✅ Team Engagement Activities
                """)

            else:

                st.success("🟢 Low Attrition Risk")

                st.markdown("""
                ### Positive Status

                ✅ Employee Appears Satisfied
                ✅ Maintain Current HR Strategy
                ✅ Continue Recognition Programs
                ✅ Encourage Career Growth
                ✅ Maintain Positive Work Culture
                """)
                st.markdown("---")

            if probability >= 0.70:

                st.error(
                    f"📌 AI Summary: Employee has {probability*100:.2f}% attrition risk. Immediate HR intervention recommended."
                )

            elif probability >= 0.40:

                st.warning(
                    f"📌 AI Summary: Employee has {probability*100:.2f}% attrition risk. Monitoring and engagement recommended."
                )

            else:

                st.success(
                    f"📌 AI Summary: Employee has only {probability*100:.2f}% attrition risk. Retention outlook is positive."
                )
                
        except Exception as e:

            st.error(
                f"Prediction Error: {e}"
            )

           

# ============================================================
# BULK PREDICTION
# ============================================================

elif page == "📁 Bulk Prediction":

    st.title("📁 Bulk CSV Prediction")

    file = st.file_uploader(
        "Upload Employee CSV File",
        type=["csv"]
    )

    if file is not None:

        df = pd.read_csv(file)

        st.subheader("📊 Uploaded Data")
        st.dataframe(df.head())

        df.columns = df.columns.str.strip()

        for col in df.columns:

            if col in encoders:

                try:
                    df[col] = encoders[col].transform(
                        df[col].astype(str)
                    )

                except:
                    df[col] = 0

        for col in features:

            if col not in df.columns:
                df[col] = 0

        df = df[features]

        pred = model.predict(df)
        prob = model.predict_proba(df)[:, 1]

        df["Prediction"] = pred
        df["Probability"] = prob

        df["Prediction"] = df["Prediction"].map({
            1: "Leave",
            0: "Stay"
        })

        st.subheader("📊 Prediction Results")
        st.dataframe(df)

        st.markdown("---")

        col1, col2 = st.columns(2)

        with col1:

            fig1 = px.pie(
                df,
                names="Prediction",
                title="Employee Distribution"
            )

            st.plotly_chart(
                fig1,
                use_container_width=True
            )

        with col2:

            fig2 = px.histogram(
                df,
                x="Probability",
                nbins=20,
                title="Risk Distribution"
            )

            st.plotly_chart(
                fig2,
                use_container_width=True
            )

        st.subheader("🚨 Top 10 High Risk Employees")

        top_risk = df.sort_values(
            by="Probability",
            ascending=False
        ).head(10)

        st.dataframe(top_risk)

        csv = df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            "⬇️ Download Results",
            csv,
            "attrition_predictions.csv",
            "text/csv"
        )

# ============================================================
# ABOUT PROJECT
# ============================================================

elif page == "ℹ️ About Project":

    st.title("ℹ️ About TRINOVA AI")

    st.markdown("""
    ### Employee Attrition Prediction System

    **Team Name:** TRINOVA AI

    **Project Type:** Machine Learning Based HR Analytics

    **Dataset:** IBM HR Analytics Dataset

    **Model Used:** Random Forest Classifier (final run)

    ### Features

    ✅ Single Employee Prediction

    ✅ Bulk CSV Prediction

    ✅ Analytics Dashboard

    ✅ Attrition Risk Analysis

    ✅ Interactive Visualizations

    ✅ Download Prediction Results

    ### AIML Summer Internship 2026

    Developed under AIML Summer Internship Program.
    """)

# ============================================================
# END
# ============================================================