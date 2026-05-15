import streamlit as st
import pandas as pd
import plotly.express as px
import joblib

# PAGE CONFIG

st.set_page_config(
    page_title="AI InsurTech Analytics",
    layout="wide"
)

# LOAD DATA

df = pd.read_csv("insurance_data.csv")

model = joblib.load("insurance_model.pkl")

encoders = joblib.load("encoders.pkl")

# CUSTOM CSS

st.markdown("""
<style>

.stApp {
    background-color: #0a0a0a;
    color: white;
}

.main-title {
    text-align: center;
    font-size: 55px;
    font-weight: bold;
    color: #FFD700;
    margin-top: 20px;
}

.sub-title {
    text-align: center;
    font-size: 20px;
    color: white;
    margin-bottom: 40px;
}

.metric-card {
    background: linear-gradient(145deg, #1c1c1c, #2a2a2a);
    padding: 25px;
    border-radius: 20px;
    text-align: center;
    border: 1px solid #FFD700;
    box-shadow: 0px 0px 15px rgba(255,215,0,0.3);
}

.metric-value {
    font-size: 35px;
    font-weight: bold;
    color: #FFD700;
}

.metric-label {
    color: white;
    font-size: 18px;
}

.prediction-box {
    background-color: #1c1c1c;
    border-left: 6px solid #FFD700;
    padding: 25px;
    border-radius: 15px;
    margin-top: 20px;
    font-size: 25px;
    color: white;
    text-align: center;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

# HEADER

st.markdown(
    '<div class="main-title">AI Insurance Risk & Claim Prediction System</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">Premium InsurTech Analytics Dashboard</div>',
    unsafe_allow_html=True
)

# HERO IMAGE

st.image(
    "https://images.unsplash.com/photo-1554224155-6726b3ff858f",
    use_container_width=True
)

# TABS

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Overview",
    "Risk Prediction",
    "Dataset",
    "Analytics Dashboard",
    "Business Insights"
])

# TAB 1 — OVERVIEW

with tab1:

    st.markdown("## Platform Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{len(df)}</div>
            <div class="metric-label">Total Customers</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        avg_premium = int(df["Premium_Amount"].mean())

        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">₹ {avg_premium}</div>
            <div class="metric-label">Average Premium</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        avg_claim = round(df["Claim_Probability"].mean(), 2)

        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{avg_claim}</div>
            <div class="metric-label">Claim Probability</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        high_risk = len(df[df["Risk_Level"] == "High"])

        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{high_risk}</div>
            <div class="metric-label">High Risk Users</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("## Key Features")

    st.write("""
    - AI-Based Insurance Risk Prediction
    - Claim Probability Analysis
    - Premium Estimation Analytics
    - Interactive Visual Dashboard
    - Realistic Indian Insurance Dataset
    - Downloadable Customer Data
    """)

# TAB 2 — RISK PREDICTION

with tab2:

    st.markdown("## Customer Risk Prediction")

    col1, col2, col3 = st.columns(3)

    with col1:
        city = st.selectbox(
            "Select City",
            encoders["City"].classes_
        )

        occupation = st.selectbox(
            "Select Occupation",
            encoders["Occupation"].classes_
        )

        age = st.slider(
            "Age",
            21,
            65,
            30
        )

    with col2:
        income = st.slider(
            "Annual Income",
            250000,
            2500000,
            600000
        )

        vehicle_type = st.selectbox(
            "Vehicle Type",
            encoders["Vehicle_Type"].classes_
        )

        vehicle_age = st.slider(
            "Vehicle Age",
            0,
            12,
            2
        )

    with col3:
        medical = st.selectbox(
            "Medical Condition",
            encoders["Medical_Condition"].classes_
        )

        driving_exp = st.slider(
            "Driving Experience",
            1,
            45,
            5
        )

        previous_claims = st.slider(
            "Previous Claims",
            0,
            4,
            1
        )

    # ENCODING

    city_encoded = encoders["City"].transform([city])[0]

    occupation_encoded = encoders["Occupation"].transform([occupation])[0]

    vehicle_encoded = encoders["Vehicle_Type"].transform([vehicle_type])[0]

    medical_encoded = encoders["Medical_Condition"].transform([medical])[0]

    # PREDICTION

    if st.button("Predict Insurance Risk"):

        prediction = model.predict([[
            city_encoded,
            occupation_encoded,
            age,
            income,
            vehicle_encoded,
            vehicle_age,
            medical_encoded,
            driving_exp,
            previous_claims
        ]])

        st.markdown(f"""
        <div class="prediction-box">
            Predicted Risk Level : {prediction[0]}
        </div>
        """, unsafe_allow_html=True)

# TAB 3 — DATASET

with tab3:

    st.markdown("## Insurance Dataset")

    st.dataframe(
        df.head(50),
        use_container_width=True
    )

    csv = df.to_csv(index=False)

    st.download_button(
        "Download Dataset",
        csv,
        "insurance_data.csv",
        "text/csv"
    )

# TAB 4 — ANALYTICS DASHBOARD

with tab4:

    st.markdown("## Advanced Analytics Dashboard")

    fig1 = px.histogram(
        df,
        x="Risk_Level",
        color="Risk_Level",
        title="Risk Level Distribution",
        template="plotly_dark"
    )

    st.plotly_chart(fig1, use_container_width=True)

    fig2 = px.scatter(
        df,
        x="Annual_Income",
        y="Premium_Amount",
        color="Risk_Level",
        hover_data=["City"],
        title="Income vs Premium",
        template="plotly_dark"
    )

    st.plotly_chart(fig2, use_container_width=True)

    fig3 = px.box(
        df,
        x="Vehicle_Type",
        y="Premium_Amount",
        color="Risk_Level",
        title="Vehicle Type vs Premium",
        template="plotly_dark"
    )

    st.plotly_chart(fig3, use_container_width=True)

    fig4 = px.pie(
        df,
        names="Medical_Condition",
        title="Medical Condition Distribution",
        template="plotly_dark"
    )

    st.plotly_chart(fig4, use_container_width=True)

    fig5 = px.bar(
        df.groupby("City")["Premium_Amount"].mean().reset_index(),
        x="City",
        y="Premium_Amount",
        title="Average Premium by City",
        template="plotly_dark"
    )

    st.plotly_chart(fig5, use_container_width=True)

    fig6 = px.density_heatmap(
        df,
        x="Age",
        y="Claim_Probability",
        title="Age vs Claim Probability",
        template="plotly_dark"
    )

    st.plotly_chart(fig6, use_container_width=True)

# TAB 5 — BUSINESS INSIGHTS

with tab5:

    st.markdown("## Business Insights & Recommendations")

    st.info("""
    High-risk customers show significantly higher claim probabilities and premium values.
    """)

    st.warning("""
    Customers with multiple previous claims and older vehicles contribute most to insurance risk.
    """)

    st.success("""
    AI-driven premium pricing can help insurance companies reduce financial losses and improve customer segmentation.
    """)

    st.markdown("## Strategic Benefits")

    st.write("""
    - Faster Insurance Underwriting
    - Automated Risk Profiling
    - Better Fraud Prevention
    - Smart Premium Optimization
    - Improved Customer Analytics
    - Data-Driven Insurance Decisions
    """)

# FOOTER

st.markdown("""
<hr style='border:1px solid #FFD700'>

<center>
<h3 style='color:#FFD700'>
AI Powered InsurTech Analytics Platform
</h3>

<p style='color:white'>
Built using Python, Streamlit, Plotly & Machine Learning
</p>

</center>
""", unsafe_allow_html=True)