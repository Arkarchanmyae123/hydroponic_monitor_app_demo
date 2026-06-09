import streamlit as st
import pandas as pd
import time
import random

st.set_page_config(page_title="Hydroponic System Monitor", page_icon="🌿", layout="wide")
st.title("🌿System Dashboard")
st.markdown("Real-time sensor monitor system")

col1, col2, col3, col4 = st.columns(4)

ph_metric = col1.empty()
ec_metric = col2.empty()
temp_metric = col3.empty()
humid_metric = col4.empty()

st.subheader("Historical Trends")
chart_placeholder = st.empty()

if 'sensor_data' not in st.session_state:
    st.session_state.sensor_data = pd.DataFrame(columns=['Time', 'pH', 'Temperature (°C)'])

st.markdown("----")
if st.button("Start Live Monitoring"):
    for i in range(50):
        current_ph = round(random.uniform(5.5, 6.5), 2)
        current_ec = round(random.uniform(1.2, 2.0), 2)
        current_temp = round(random.uniform(22.0, 26.0), 1)
        current_humidity = round(random.uniform(50, 70), 1)
        current_time = pd.Timestamp.now().strftime('%H:%M:%S')

        ph_metric.metric(label="pH Level", value=current_ph, delta=round(current_ph - 6.0, 2))
        ec_metric.metric(label="Electrical Conductivity (mS/cm)", value=current_ec)
        temp_metric.metric(label="Water Temp (°C)", value=current_temp)
        humid_metric.metric(label="Environment Humidity (%)", value=f"{current_humidity}%")

        new_data = pd.DataFrame({
            'Time': [current_time], 
            'pH': [current_ph], 
            'Temperature (°C)': [current_temp]
        })
        st.session_state.sensor_data = pd.concat([st.session_state.sensor_data, new_data], ignore_index=True)

        if len(st.session_state.sensor_data) > 20:
            st.session_state.sensor_data = st.session_state.sensor_data.iloc[1:]

        chart_placeholder.line_chart(
            st.session_state.sensor_data.set_index('Time')[['pH', 'Temperature (°C)']],
            height=300
        )

        time.sleep(1)