import streamlit as st
import pickle
import pandas as pd

# Load model
model = pickle.load(open('safety_model.pkl', 'rb'))

st.title("🚨 Industrial Safety Monitoring System")
st.write("This AI system predicts safety levels using environmental sensor data.")

co = st.number_input("CO Level")
ch4 = st.number_input("Methane Level")
temp = st.number_input("Temperature")
hum = st.number_input("Humidity")

if st.button("Check Safety"):

    result = model.predict([[co, ch4, temp, hum]])

    if result[0] == 0:
        st.success("✅ SAFE ENVIRONMENT")
        st.write("All parameters are under safe limits.")

    elif result[0] == 1:
        st.warning("⚠️ WARNING LEVEL")
        st.write("Conditions are becoming unsafe. Monitor closely.")

    else:
        st.error("🚨 DANGEROUS ENVIRONMENT")
        st.write("Immediate action required! Evacuate area.")

# Graph section
data = {
    "Parameter": ["CO", "CH4", "Temperature", "Humidity"],
    "Value": [co, ch4, temp, hum]
}

df = pd.DataFrame(data)

st.subheader("📊 Sensor Data Visualization")
st.bar_chart(df.set_index("Parameter"))