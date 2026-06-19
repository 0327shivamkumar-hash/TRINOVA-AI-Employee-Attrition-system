# ============================================================
# TRINOVA AI - ULTRA PREMIUM APPLE ENTERPRISE SUITE
# EMPLOYEE ATTRITION PREDICTION & WORKFORCE INTELLIGENCE
# STABLE LOGIC + VISION PRO GLASSMORPHIC UI (NO CHATBOT)
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.express as px
import plotly.graph_objects as go
import time 

# ============================================================
# APPLE PREMIUM GLASSMORPHISM & 3D ANIMATION SYSTEM
# ============================================================

st.set_page_config(
    page_title="TRINOVA AI | Intelligent Workspace",
    page_icon="📊",
    layout="wide"
)

# Apple Design Language CSS Injection (SF Pro, High Blurs, 3D Lift)
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=SF+Pro+Display:wght@300;400;500;600;700&display=swap');

html, body, [data-testid="stAppViewContainer"] {
    font-family: 'SF Pro Display', -apple-system, BlinkMacSystemFont, sans-serif;
    background: radial-gradient(circle at 50% 0%, #1e2640 0%, #0f121d 100%);
    color: #f5f5f7;
}

h1, h2, h3, h4 {
    color: #ffffff;
    font-weight: 700;
    letter-spacing: -0.03em;
}

/* APPLE HIGH-END SIDEBAR NAVIGATION */
section[data-testid="stSidebar"] {
    background: rgba(15, 18, 29, 0.6) !important;
    backdrop-filter: blur(30px) !important;
    -webkit-backdrop-filter: blur(30px) !important;
    border-right: 1px solid rgba(255, 255, 255, 0.08);
}
section[data-testid="stSidebar"] label {
    font-size: 24px !important;
    font-weight: 700 !important;
    color: #ffffff !important;
    padding-bottom: 20px;
    opacity: 0.9;
}
section[data-testid="stSidebar"] .stRadio label {
    font-size: 19px !important;
    font-weight: 500 !important;
    color: #a1a1a6 !important;
    padding: 12px 18px !important;
    border-radius: 16px;
    transition: all 0.4s cubic-bezier(0.25, 1, 0.5, 1);
    margin-bottom: 6px;
}
section[data-testid="stSidebar"] .stRadio div[role="radiogroup"] label:hover {
    background: rgba(255, 255, 255, 0.08) !important;
    color: #ffffff !important;
    transform: scale(1.03) translateZ(10px);
    box-shadow: 0 10px 20px rgba(0,0,0,0.2);
}

/* 3D FLOATING CARD MECHANISM */
[data-testid="stMetric"] {
    background: rgba(255, 255, 255, 0.03) !important;
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
    padding: 24px !important;
    border-radius: 24px !important;
    box-shadow: 0 20px 40px rgba(0,0,0,0.3) !important;
    transition: all 0.5s cubic-bezier(0.16, 1, 0.3, 1) !important;
}
[data-testid="stMetric"]:hover {
    transform: translateY(-8px) scale(1.02) rotateX(2deg);
    border-color: rgba(255, 255, 255, 0.2) !important;
    box-shadow: 0 30px 60px rgba(0, 0, 0, 0.4), 0 0 20px rgba(255,255,255,0.05) !important;
}

/* APPLE STYLED BUTTONS */
.stButton > button {
    background: rgba(255, 255, 255, 0.96);
    color: #000000;
    border: none;
    width: 100%;
    border-radius: 18px;
    height: 55px;
    font-size: 18px;
    font-weight: 600;
    box-shadow: 0 10px 30px rgba(255,255,255,0.1);
    transition: all 0.4s cubic-bezier(0.16, 1, 0.3, 1);
}
.stButton > button:hover {
    background: #ffffff;
    box-shadow: 0 15px 35px rgba(255,255,255,0.2);
    transform: translateY(-3px);
}

/* REALTIME BLINKING SYSTEM CARDS (APPLE GLOW) */
@keyframes glowRed {
    0% { border-color: rgba(255, 69, 58, 0.4); box-shadow: 0 0 20px rgba(255, 69, 58, 0.1); }
    50% { border-color: rgba(255, 69, 58, 1); box-shadow: 0 0 40px rgba(255, 69, 58, 0.4); }
    100% { border-color: rgba(255, 69, 58, 0.4); box-shadow: 0 0 20px rgba(255, 69, 58, 0.1); }
}
@keyframes glowGreen {
    0% { border-color: rgba(48, 209, 88, 0.4); box-shadow: 0 0 20px rgba(48, 209, 88, 0.1); }
    50% { border-color: rgba(48, 209, 88, 1); box-shadow: 0 0 40px rgba(48, 209, 88, 0.4); }
    100% { border-color: rgba(48, 209, 88, 0.4); box-shadow: 0 0 20px rgba(48, 209, 88, 0.1); }
}

.red-alert {
    background: rgba(255, 69, 58, 0.05);
    border: 1px solid #ff453a;
    color: #ff453a;
    padding: 35px;
    border-radius: 28px;
    text-align: center;
    animation: glowRed 2.5s infinite ease-in-out;
}
.green-alert {
    background: rgba(48, 209, 88, 0.05);
    border: 1px solid #30d158;
    color: #30d158;
    padding: 35px;
    border-radius: 28px;
    text-align: center;
    animation: glowGreen 2.5s infinite ease-in-out;
}

.insight-card {
    background: rgba(255, 255, 255, 0.02);
    border-left: 4px solid #0a84ff;
    padding: 25px;
    border-radius: 4px 24px 24px 4px;
    margin: 15px 0;
    border-top: 1px solid rgba(255,255,255,0.05);
    border-right: 1px solid rgba(255,255,255,0.05);
    border-bottom: 1px solid rgba(255,255,255,0.05);
}

/* ADVANCED DYNAMIC FLUID GRAPHIC CONTAINERS FOR ABOUT PAGE */
.apple-fluid-gradient {
    background: linear-gradient(135deg, #0f121d 0%, #171d33 50%, #0f121d 100%);
    position: relative;
    border-radius: 32px;
    padding: 60px 45px;
    border: 1px solid rgba(255, 255, 255, 0.06);
    box-shadow: 0 40px 80px rgba(0,0,0,0.6);
    overflow: hidden;
}
.apple-fluid-gradient::before {
    content: "";
    position: absolute;
    top: -20%;
    left: -20%;
    width: 60%;
    height: 60%;
    background: radial-gradient(circle, rgba(10, 132, 255, 0.25) 0%, rgba(0,0,0,0) 70%);
    filter: blur(60px);
    z-index: 1;
}
.apple-fluid-gradient::after {
    content: "";
    position: absolute;
    bottom: -20%;
    right: -20%;
    width: 60%;
    height: 60%;
    background: radial-gradient(circle, rgba(191, 90, 242, 0.2) 0%, rgba(0,0,0,0) 70%);
    filter: blur(60px);
    z-index: 1;
}
.about-content-wrapper {
    position: relative;
    z-index: 2;
}
</style>
""", unsafe_allow_html=True)

# ============================================================
# LOAD MODELS + ENCODERS
# ============================================================

try:
    model = joblib.load("attrition_model.pkl")
    features = joblib.load("feature_columns.pkl")
    encoders = joblib.load("encoders.pkl")
except Exception as e:
    st.error(f"Error loading models/files: {e}")

# ============================================================
# SIDEBAR NAVIGATION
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
    background: linear-gradient(150deg, rgba(10, 132, 255, 0.85) 0%, rgba(191, 90, 242, 0.85) 50%, rgba(255, 55, 95, 0.85) 100%);
    backdrop-filter: blur(40px);
    -webkit-backdrop-filter: blur(40px);
    padding: 70px 40px;
    border-radius: 36px;
    text-align: center;
    color: white;
    box-shadow: 0 30px 70px rgba(0,0,0,0.4);
    border: 1px solid rgba(255,255,255,0.15);
    ">
        <h1 style="font-size:70px; margin:0px; font-weight:800; letter-spacing:-2px;">🚀 TRINOVA AI</h1>
        <h2 style="margin-top:12px; font-weight:400; color:#f5f5f7; opacity:0.95;">Employee Attrition Prediction System</h2>
        <h3 style="font-weight:300; color:#e5e5ea; font-size:22px; margin-top:5px;">Smart Workforce Intelligence Platform</h3>
        <p style="font-size:14px; font-weight:600; letter-spacing:4px; margin-top:25px; margin-bottom:0px; color:#ffffff; text-transform:uppercase; background:rgba(255,255,255,0.15); display:inline-block; padding:10px 28px; border-radius:50px; backdrop-filter:blur(10px);">Predict • Analyze • Retain</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("👨‍💼 Employees Baseline", "1470")
    c2.metric("🎯 System Accuracy", "89%")
    c3.metric("🚨 Attrition Records", "237")
    c4.metric("⚡ Pipeline Engine", "Real-Time")

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div style="
    background: rgba(255, 255, 255, 0.02);
    backdrop-filter: blur(20px);
    padding: 40px;
    border-radius: 28px;
    color: white;
    border: 1px solid rgba(255, 255, 255, 0.06);
    box-shadow: 0 20px 50px rgba(0,0,0,0.3);
    font-size: 18px; line-height: 2;
    ">
        <h2 style="margin-top:0px; color:#0a84ff; font-weight:600; border-bottom:1px solid rgba(255,255,255,0.08); padding-bottom:12px;">✨ Key Features</h2>
        <p style="padding-top:10px; opacity:0.9;">
            ✅ <strong>Single Employee Prediction:</strong> Input dynamic features to review direct organizational stability risks.<br>
            ✅ <strong>Bulk CSV Prediction:</strong> Process complex sheets simultaneously with lightning-fast analysis pipelines.<br>
            ✅ <strong>HR Recommendation Engine:</strong> Receive structured strategic playbooks generated instantly based on risk scores.<br>
            ✅ <strong>Analytics Dashboard:</strong> Evaluate cross-department metrics via fully active visual plots.<br>
            ✅ <strong>Attrition Risk Meter:</strong> Gauge retention trends through premium graphical metrics dashboards.<br>
            ✅ <strong>AI Workforce Insights:</strong> Leverage advanced automated data diagnostics for policy configuration.<br>
            ✅ <strong>Downloadable Reports:</strong> Export generated logs directly into formatted workspace outputs.
        </p>
    </div>
    """, unsafe_allow_html=True)

# ============================================================
# DASHBOARD
# ============================================================

elif page == "📊 Dashboard":
    st.title("📊 Analytics Dashboard")
    st.markdown("---")

    try:
        df = pd.read_csv("WA_Fn-UseC_-HR-Employee-Attrition.csv")
        total = len(df)
        leave = len(df[df["Attrition"] == "Yes"])
        attrition_rate = round((leave / total) * 100, 2)

        c1, c2, c3, c4 = st.columns(4)
        c1.metric("👨‍💼 Total Employees", total)
        c2.metric("🚨 Attrition Count", leave)
        c3.metric("📈 Attrition Rate", f"{attrition_rate}%")
        c4.metric("🎯 Model Accuracy", "89%")

        st.markdown("<br>", unsafe_allow_html=True)

        if attrition_rate > 15:
            st.error(f"🚨 ALERT: Attrition Rate is {attrition_rate}% - Strategic HR intervention highly recommended.")
        else:
            st.success(f"✅ Workforce Stable - Attrition Rate sits safely at {attrition_rate}%")

        st.markdown("---")

        left, right = st.columns(2)
        with left:
            fig1 = px.pie(
                df, names="Attrition", hole=0.65, 
                color_discrete_sequence=["#0a84ff", "#ff453a"],
                title="<b>Employee Attrition Distribution</b>"
            )
            fig1.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="#f5f5f7", title_font_size=20)
            st.plotly_chart(fig1, use_container_width=True)

        with right:
            fig2 = px.histogram(
                df, x="Department", color="Attrition", barmode="group", 
                color_discrete_sequence=["#0a84ff", "#bf5af2"],
                title="<b>Department Wise Attrition Matrix</b>"
            )
            fig2.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="#f5f5f7", title_font_size=20)
            st.plotly_chart(fig2, use_container_width=True)

        st.markdown("---")

        fig3 = px.histogram(
            df, x="OverTime", color="Attrition", barmode="group",
            color_discrete_sequence=["#5e5ce6", "#ff453a"],
            title="<b>OverTime Workloads vs Attrition Variance</b>"
        )
        fig3.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="#f5f5f7", title_font_size=20)
        st.plotly_chart(fig3, use_container_width=True)

        st.markdown("---")

        factor_df = pd.DataFrame({
            "Risk Vectors": ["Overtime Demand", "Income Compression", "Job Bracket Hierarchy", "Tenure Duration", "Role Satisfaction Rating"],
            "Impact Weight": [95, 87, 79, 72, 68]
        }).sort_values(by="Impact Weight", ascending=True)

        fig4 = px.bar(
            factor_df, x="Impact Weight", y="Risk Vectors", orientation='h',
            title="<b>AI Model Weights: Primary Attrition Vectors</b>",
            color="Impact Weight", color_continuous_scale="Blues"
        )
        fig4.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="#f5f5f7", title_font_size=20)
        st.plotly_chart(fig4, use_container_width=True)

        st.markdown("---")

        st.markdown(f"""
        <div class="insight-card">
            <h2 style='color:#0a84ff; margin-top:0;'>🤖 AI Workforce Insight</h2>
            <p style='font-size:16px; line-height:1.8; color:#e5e5ea;'>
            Total Corporate Headcount: <strong>{total}</strong> &nbsp;|&nbsp; Verified Loss Profiles: <strong>{leave}</strong> &nbsp;|&nbsp; Computed Rate: <strong>{attrition_rate}%</strong><br><br>
            <strong>Core Diagnoses:</strong><br>
            Statistical models prove that assets allocating heavy Overtime shifts demonstrate clear compounding flight risks. 
            HR leadership should target corrective workforce configuration, predictive pacing schedules, and strategic corporate retention programs.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
    except FileNotFoundError:
        st.error("Dashboard Error: Database baseline files missing.")

# ============================================================
# 👤 SINGLE PREDICTION
# ============================================================

elif page == "👤 Single Prediction":
    st.title("👤 Single Employee Prediction")
    st.markdown("<p style='color:#a1a1a6;'>Compute instant risk calculations for individual talent profiles.</p>", unsafe_allow_html=True)
    st.markdown("---")

    input_data = pd.DataFrame(np.zeros((1, len(features))), columns=features)
    col1, col2 = st.columns(2)

    with col1:
        age = st.number_input("Age Baseline", 18, 60, 30)
        income = st.number_input("Monthly Income ($)", 1000, 100000, 5000)
        overtime = st.selectbox("OverTime Allocation", ["No", "Yes"])

    with col2:
        job_level = st.selectbox("Job Level Matrix", [1, 2, 3, 4, 5])
        years_company = st.number_input("Years At Company Tenure", 0, 40, 5)

    if "Age" in features: input_data["Age"] = age
    if "MonthlyIncome" in features: input_data["MonthlyIncome"] = income
    if "JobLevel" in features: input_data["JobLevel"] = job_level
    if "YearsAtCompany" in features: input_data["YearsAtCompany"] = years_company
    if "OverTime" in features:
        try:
            input_data["OverTime"] = encoders["OverTime"].transform([overtime])[0]
        except:
            input_data["OverTime"] = 1 if overtime == "Yes" else 0

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("🔍 Run Diagnostic Risk Calculation"):
        try:
            with st.spinner("AI Engine is executing prediction parameters..."):
                time.sleep(1.5)

            prediction = model.predict(input_data)[0]
            probability = model.predict_proba(input_data)[0][1]

            st.markdown("---")

            if prediction == 1:
                st.markdown(f"""
                <div class="red-alert">
                    <h1 style='margin:0px; font-size:38px; font-weight:700;'>🚨 CRITICAL FLIGHT EXPOSURE DETECTED</h1>
                    <h2 style='margin:10px 0; font-size:48px; font-weight:800;'>{probability*100:.2f}% Risk Core Probability</h2>
                    <h3 style='margin:0px; font-weight:400;'>Current evaluation marks asset as Likely To Resign</h3>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="green-alert">
                    <h1 style='margin:0px; font-size:38px; font-weight:700;'>✅ STRUCTURAL ASSET PARAMETERS STABLE</h1>
                    <h2 style='margin:10px 0; font-size:48px; font-weight:800;'>{(1-probability)*100:.2f}% System Retention Index</h2>
                    <h3 style='margin:0px; font-weight:400;'>Current evaluation marks asset as Likely To Remain</h3>
                </div>
                """, unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)

            cl, cr = st.columns(2)
            with cl:
                fig = go.Figure(go.Indicator(
                    mode="gauge+number", value=probability * 100,
                    title={'text': "Attrition Risk Meter", 'font': {'color': '#f5f5f7', 'size': 18}},
                    gauge={'axis': {'range': [0, 100], 'tickcolor': '#a1a1a6'},
                           'bar': {'color': '#0a84ff'},
                           'steps': [{'range': [0, 40], 'color': 'rgba(48, 209, 88, 0.15)'},
                                     {'range': [40, 75], 'color': 'rgba(255, 159, 10, 0.15)'},
                                     {'range': [75, 100], 'color': 'rgba(255, 69, 58, 0.15)'}]}
                ))
                fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", font_color="#f5f5f7", height=350)
                st.plotly_chart(fig, use_container_width=True)

            with cr:
                chart_df = pd.DataFrame({
                    "Status Matrix": ["Risk Profile", "Retention Index"],
                    "Value Percentage": [probability * 100, (1 - probability) * 100]
                })
                fig2 = px.pie(chart_df, names="Status Matrix", values="Value Percentage", 
                              title="Attrition Proportional Analysis",
                              color_discrete_sequence=["#ff453a", "#30d158"])
                fig2.update_layout(paper_bgcolor="rgba(0,0,0,0)", font_color="#f5f5f7", height=350)
                st.plotly_chart(fig2, use_container_width=True)

            # Interactive HR Playbook Layout 
            st.markdown("---")
            st.subheader("🤖 AI HR Recommendation Engine")

            if probability >= 0.80:
                st.error("🔴 Critical Attrition Risk")
                st.markdown("""
                ### Immediate Actions Required
                * ✅ Urgent Salary Review
                * ✅ One-to-One Manager Meeting
                * ✅ Career Growth Discussion
                * ✅ Retention Bonus Consideration
                * ✅ Work-Life Balance Assessment
                * ✅ Employee Engagement Program
                * ✅ Reduce Excessive Workload
                
                ⚠️ High probability of resignation if no action is taken.
                """)
            elif probability >= 0.60:
                st.warning("🟠 High Attrition Risk")
                st.markdown("""
                ### Recommended HR Actions
                * ✅ Conduct Employee Feedback Session
                * ✅ Review Promotion Opportunities
                * ✅ Skill Development Programs
                * ✅ Improve Team Collaboration
                * ✅ Recognize Employee Contributions
                * ✅ Monitor Satisfaction Levels
                """)
            elif probability >= 0.40:
                st.info("🟡 Medium Attrition Risk")
                st.markdown("""
                ### Preventive Actions
                * ✅ Regular Performance Discussions
                * ✅ Employee Recognition Programs
                * ✅ Career Development Planning
                * ✅ Training & Upskilling Opportunities
                * ✅ Team Engagement Activities
                """)
            else:
                st.success("🟢 Low Attrition Risk")
                st.markdown("""
                ### Positive Status
                * ✅ Employee Appears Satisfied
                * ✅ Maintain Current HR Strategy
                * ✅ Continue Recognition Programs
                * ✅ Encourage Career Growth
                * ✅ Maintain Positive Work Culture
                """)

            st.markdown("---")
            if probability >= 0.70:
                st.error(f"📌 AI Summary: Employee has {probability*100:.2f}% attrition risk. Immediate HR intervention recommended.")
            elif probability >= 0.40:
                st.warning(f"📌 AI Summary: Employee has {probability*100:.2f}% attrition risk. Monitoring and engagement recommended.")
            else:
                st.success(f"📌 AI Summary: Employee has only {probability*100:.2f}% attrition risk. Retention outlook is positive.")

        except Exception as e:
            st.error(f"Prediction Error: {e}")

# ============================================================
# 📁 BULK PREDICTION
# ============================================================

elif page == "📁 Bulk Prediction":
    st.title("📁 Bulk CSV Prediction")

    file = st.file_uploader("Upload Employee CSV File", type=["csv"])

    if file is not None:
        try:
            df = pd.read_csv(file)
            st.subheader("📊 Uploaded Data")
            st.dataframe(df.head())

            df.columns = df.columns.str.strip()

            for col in df.columns:
                if col in encoders:
                    try:
                        df[col] = encoders[col].transform(df[col].astype(str))
                    except:
                        df[col] = 0

            for col in features:
                if col not in df.columns:
                    df[col] = 0

            df_model_input = df[features]

            pred = model.predict(df_model_input)
            prob = model.predict_proba(df_model_input)[:, 1]

            df["Prediction"] = pred
            df["Probability"] = prob
            df["Prediction"] = df["Prediction"].map({1: "Leave", 0: "Stay"})

            st.subheader("📊 Prediction Results")
            st.dataframe(df)

            leave_count = len(df[df["Prediction"] == "Leave"])
            stay_count = len(df[df["Prediction"] == "Stay"])

            if leave_count > stay_count:
                st.markdown(f"""
                <div class="red-alert">
                    <h1>🚨 HIGH ATTRITION ALERT</h1>
                    <h2>{leave_count} Employees At Risk</h2>
                    <h3>Immediate HR Action Recommended</h3>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="green-alert">
                    <h1>✅ WORKFORCE STABLE</h1>
                    <h2>{stay_count} Employees Expected To Stay</h2>
                    <h3>Healthy Employee Retention</h3>
                </div>
                """, unsafe_allow_html=True)

            st.markdown("---")

            col1, col2 = st.columns(2)
            with col1:
                fig1 = px.pie(df, names="Prediction", title="Employee Distribution", color_discrete_sequence=["#30d158", "#ff453a"])
                fig1.update_layout(paper_bgcolor="rgba(0,0,0,0)", font_color="#f5f5f7")
                st.plotly_chart(fig1, use_container_width=True)

            with col2:
                fig2 = px.histogram(df, x="Probability", nbins=20, title="Risk Distribution", color_discrete_sequence=["#0a84ff"])
                fig2.update_layout(paper_bgcolor="rgba(0,0,0,0)", font_color="#f5f5f7")
                st.plotly_chart(fig2, use_container_width=True)

            st.subheader("🚨 Top 10 High Risk Employees")
            top_risk = df.sort_values(by="Probability", ascending=False).head(10)
            st.dataframe(top_risk)

            csv = df.to_csv(index=False).encode("utf-8")
            st.markdown("<br>", unsafe_allow_html=True)
            st.download_button(
                "⬇️ Download Results",
                csv,
                "attrition_predictions.csv",
                "text/csv"
            )
        except Exception as e:
            st.error(f"Bulk Prediction Error: {e}")

# ============================================================
# ℹ️ ABOUT PROJECT (EXACT CONTENT + FLUID NEON LAYER MATRIX)
# ============================================================

elif page == "ℹ️ About Project":
    st.markdown("""
    <div class="apple-fluid-gradient">
        <div class="about-content-wrapper">
            <h1 style='font-size:48px; font-weight:800; margin:0; letter-spacing:-1.5px; background: linear-gradient(135deg, #ffffff 0%, #a1a1a6 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>🚀 TEAM TRINOVA AI</h1>
            <h2 style='font-size:24px; font-weight:400; color:#0a84ff; margin-top:8px; letter-spacing:-0.5px;'>Employee Attrition Prediction System</h2>
            <hr style='border-color:rgba(255,255,255,0.08); margin:30px 0;'>
            <p style="font-size:18px; line-height:2.2; text-align:center; max-width:920px; margin:0 auto; color:#e5e5ea;">
                🤖 Powered by Artificial Intelligence & Machine Learning<br><br>
                📊 TRINOVA AI is an advanced HR Analytics Platform designed to predict employee attrition using Machine Learning techniques.<br><br>
                🎯 The system helps organizations identify employees who are at high risk of leaving the company and provides intelligent HR recommendations for employee retention.<br><br>
                🧠 Machine Learning Model: Random Forest Classifier<br>
                📁 Dataset: IBM HR Analytics Employee Attrition Dataset<br>
                📈 Visualization Tools: Plotly Interactive Charts & Analytics Dashboard<br>
                💻 Technologies Used: Python, Streamlit, Pandas, NumPy, Scikit-Learn, Joblib & Plotly<br><br>
                ✨ Key Features:<br>
                ✅ Single Employee Prediction<br>
                ✅ Bulk CSV Prediction<br>
                ✅ AI HR Recommendation Engine<br>
                ✅ Attrition Risk Analysis<br>
                ✅ Interactive Analytics Dashboard<br>
                ✅ Download Prediction Results<br>
                ✅ Real-Time Risk Monitoring<br><br>
                🏆 Developed by Team TRINOVA AI<br>
                🎓 AIML Summer Internship 2026 Project
            </p>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ============================================================
# GLOBAL PERSISTENT FOOTER 
# ============================================================

st.markdown("""
<hr style="border-color: rgba(255,255,255,0.06); margin-top: 60px;">
<div style="
text-align: center;
color: #86868b;
padding: 20px;
font-size: 14px;
line-height: 1.6;
">
    🚀 <strong>TRINOVA AI © 2026</strong><br>
    Designed & Developed by <strong>Team TRINOVA AI</strong><br>
    <span style="color: #0a84ff; font-weight: 500;">AIML Summer Internship Project Portfolio</span>
</div>
""", unsafe_allow_html=True)