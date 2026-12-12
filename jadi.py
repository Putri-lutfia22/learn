import streamlit as st
import pandas as pd
# import joblib



from deploy import Dust, Dust_feed, Time, about

st.set_page_config(
    page_title="Predictive Maintenance Dashboard",
    page_icon="⚙️",
    layout="wide"
)
# load the trained model
# model = joblib.load("rul_model_5.pkl")

menu = st.sidebar.selectbox(
    "Navigation",
    [
        "🏠 Home",
        "📊 Project Overview",
        "📈 RUL Prediction",
        "👩‍💼 About Me"
    ]
)

# Function Home
def home():
   
    st.title("⚙️ Predictive Maintenance Dashboard")

    st.image("Preventive to Predictive Maintenance/gambar 1.jpeg", use_container_width=True)

    st.subheader("Remaining Useful Life (RUL) Prediction")

    st.success("🤖 Random Forest Regressor | Machine Learning Project")

    st.write("""
    This dashboard predicts Remaining Useful Life (RUL)
    using Machine Learning to support Predictive Maintenance.
    """)


    st.info("""
    🟢 Healthy : RUL > 150 Hours

    🟡 Maintenance Recommended : 50 ≤ RUL ≤ 150 Hours

    🔴 Critical Condition : RUL < 50 Hours
    """)

    st.caption("👩‍💻 Developed by Putri")


# function predict
def predict_rul():

    st.title("📈 RUL Prediction")

    Data_No = st.number_input(
        "Data Number",
        min_value=1,
        value=1
    )

    Differential_pressure = st.number_input(
        "Differential Pressure",
        min_value=0.0,
        value=0.0
    )

    Flow_rate = st.number_input(
        "Flow Rate",
        min_value=0.0,
        value=0.0
    )

    Time = st.number_input(
        "Operating Time",
        min_value=0.0,
        value=0.0
    )

    Dust_feed = st.number_input(
        "Dust Feed",
        min_value=0.0,
        value=0.0
    )

    Dust = st.selectbox(
        "Dust Type",
        [1, 2, 3]
    )

    if st.button("🔮 Predict RUL"):

        sample = pd.DataFrame({
            "Data_No": [Data_No],
            "Differential_pressure": [Differential_pressure],
            "Flow_rate": [Flow_rate],
            "Time": [Time],
            "Dust_feed": [Dust_feed],
            "Dust": [Dust]
        })

        prediction = model.predict(sample)[0]

        st.subheader("📊 Prediction Result")

        st.metric(
            "Predicted Remaining Useful Life",
            f"{prediction:.2f} Hours"
        )

        if prediction < 50:
            st.error("🚨 Critical Condition")

        elif prediction < 150:
            st.warning("⚠️ Maintenance Recommended")

        else:
            st.success("✅ Equipment Condition Healthy")



# Create data frame
def project_overview():

    st.title("📊 Project Overview")

    st.markdown("""
    ### Project Summary

    This project aims to predict the Remaining Useful Life (RUL)
    of industrial filtration equipment using Machine Learning.

    The prediction supports Predictive Maintenance strategies
    by estimating when equipment may require maintenance.
    """)

    st.markdown("### 🤖 Model Information")

    st.info("""
    • Best Model : Random Forest Regressor

    • Target : Remaining Useful Life (RUL)

    • Use Case : Predictive Maintenance
    """)

    st.markdown("### ⚙️ Features Used")

    st.write("""
    - Data_No
    - Differential Pressure
    - Flow Rate
    - Operating Time
    - Dust Feed
    - Dust Type
    """)

# Predict RUL
# About Me
def about():

    st.title("👩‍💼 About Me")

    st.markdown("""
    Hello! I'm [Putri], a data scientist passionate about
    predictive maintenance and machine learning applications
    in industrial settings.

    Feel free to connect with me on [LinkedIn](https://www.linkedin.com/in/putri-lutfia-bb240942b/)
    or check out my projects on [GitHub](https://github.com/dashboard).
    """)

if menu == "🏠 Home":
    home()

elif menu == "📊 Project Overview":
    project_overview()

elif menu == "📈 RUL Prediction":
    predict_rul()

elif menu == "👩‍💼 About Me":
    about()
    
