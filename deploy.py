
# prepare the libraries
import pandas as pd
import streamlit as st
import pandas as pd
import pickle
import time
import joblib
from PIL import Image

st.title("🔧 Predictive Maintenance & RUL Prediction")

st.markdown("""
### About This Project

This project applies Machine Learning to predict
**Remaining Useful Life (RUL)** of filtration equipment.

The prediction is generated using operational variables such as:

- Differential Pressure
- Flow Rate
- Time
- Dust Feed
- Dust Type

The objective is to support predictive maintenance strategies,
reduce unexpected downtime, and improve operational efficiency.
""")
# load the model

from datetime import datetime


st.image("gambar 1.jpeg")

st.markdown("""
##### 👩‍💻 Developed by Putri
""")

# sidebar
with st.sidebar:
    st.write("""
    **Putri**

    Transitioning into Data Analytics and Machine Learning, with a strong
    interest in Predictive Maintenance, Industrial Analytics, and Data
    Visualization.
    """)
    button = st.button("Choose a option")
st.sidebar.title("🔧 Predictive Maintenance")
add_selected = st.sidebar.selectbox(
    "Choose a option",
    ("🏠Home", "🔮Predictive Maintenance", "📈RUL Prediction", "👩‍💻 About Me")
)



st.set_page_config(
    page_title="Predictive Maintenance Dashboard",
    page_icon="⚙️",
    layout="wide"
)
import joblib

model = joblib.load("rul_model_5.pkl")

# Function About
def home():

    st.title("⚙️ Predictive Maintenance & RUL Prediction")

    st.image("gambar.jpg")

    st.markdown("""
    ## About This Project

    This project applies Machine Learning to predict Remaining Useful Life (RUL) of filtration equipment.

    The prediction is generated using operational variables such as:

    - Differential Pressure
    - Flow Rate
    - Time
    - Dust Feed
    - Dust Type
    """)

def about():
    st.header("About This Project")
    st.write("This project applies Machine Learning to predict **Remaining Useful Life (RUL)** of filtration equipment.")
    st.write("The prediction is generated using operational variables such as:")
    st.write("You can use this dashboard to support predictive maintenance strategies, reduce unexpected downtime, and improve operational efficiency.")

# Function Predictive Maintenance
def predictive_maintenance():
    st.sidebar.write("Predictive Maintenance Content")
    Differential_pressure = st.sidebar.number_input(
    "Differential Pressure",
    min_value=0.0
)

Flow_rate = st.sidebar.number_input(
    "Flow Rate",
    min_value=0.0
)

Time = st.sidebar.number_input(
    "Operating Time",
    min_value=0.0
)

Dust_feed = st.sidebar.number_input(
    "Dust Feed",
    min_value=0.0
)

Dust = st.sidebar.selectbox(
    "Dust Type",
    [1, 2, 3]
)
Differential_pressure = st.sidebar.number_input(
    "Differential Pressure",
    min_value=0.0,
    value=0.0,
    key="dp"
)

Flow_rate = st.sidebar.number_input(
    "Flow Rate",
    min_value=0.0,
    value=0.0,
    key="flow"
)

Time = st.sidebar.number_input(
    "Operating Time",
    min_value=0.0,
    value=0.0,
    key="time"
)

Dust_feed = st.sidebar.number_input(
    "Dust Feed",
    min_value=0.0,
    value=0.0,
    key="dust_feed"
)

Dust = st.sidebar.selectbox(
    "Dust Type",
    [1, 2, 3],
    key="dust_type"
)

features = pd.DataFrame({
    "Differential_pressure":[Differential_pressure],
    "Flow_rate":[Flow_rate],
    "Time":[Time],
    "Dust_feed":[Dust_feed],
    "Dust":[Dust]
})

if st.sidebar.button("🔮 Predict RUL"):

    with st.spinner("Analyzing equipment condition..."):

        prediction = model.predict(features)[0]

    st.divider()

    st.subheader("📊 Prediction Result")

    st.metric(
        label="Remaining Useful Life",
        value=f"{prediction:.2f} Hours"
    )

    if prediction < 50:
        st.error(
            f"🚨 Critical Condition Detected\n\nEstimated RUL: {prediction:.2f} Hours"
        )

    elif prediction < 150:
        st.warning(
            f"⚠️ Maintenance Recommended\n\nEstimated RUL: {prediction:.2f} Hours"
        )

    else:
        st.success(
            f"✅ Equipment Condition Healthy\n\nEstimated RUL: {prediction:.2f} Hours"
        )

if add_selected == "🏠Home":
    home()

elif add_selected == "📈RUL Prediction":
    predictive_maintenance()

elif add_selected == "👩‍💼 About Me":
    about()
