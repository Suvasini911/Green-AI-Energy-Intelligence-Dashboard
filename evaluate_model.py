import streamlit as st
import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go


st.set_page_config(
    page_title="Green AI Energy Optimizer",
    page_icon="",
    layout="wide"
)


model = joblib.load("models/energy_model.pkl")


st.title(" Green AI Energy Intelligence Dashboard")
st.markdown("AI-Powered Energy Optimization & Carbon Reduction Platform")
st.divider()


st.sidebar.header(" Input Parameters")

hour = st.sidebar.slider("Hour of Day", 0, 23, 12)
day = st.sidebar.slider("Day of Month", 1, 31, 15)
month = st.sidebar.slider("Month", 1, 12, 6)
reactive = st.sidebar.number_input("Reactive Power", min_value=0.0, value=0.5)

electricity_rate = st.sidebar.number_input("Electricity Cost (₹ per kWh)", value=6.0)
emission_factor = st.sidebar.number_input("Carbon Emission Factor (kg CO2 per kWh)", value=0.82)

predict_button = st.sidebar.button(" Run AI Prediction")

st.divider()


if predict_button:

    prediction = model.predict([[hour, day, month, reactive]])[0]

    carbon = prediction * emission_factor
    cost = prediction * electricity_rate

    optimized = prediction * 0.85
    savings_energy = prediction - optimized
    savings_cost = savings_energy * electricity_rate
    savings_carbon = savings_energy * emission_factor

    #
    st.subheader(" Energy Metrics")

    col1, col2, col3 = st.columns(3)

    col1.metric("Predicted Energy (kWh)", round(prediction, 2))
    col2.metric("Estimated Cost (₹)", round(cost, 2))
    col3.metric("Carbon Emission (kg CO2)", round(carbon, 2))

    st.divider()

    
    st.subheader("Optimization Impact")

    col4, col5, col6 = st.columns(3)

    col4.metric("Energy Saved (kWh)", round(savings_energy, 2))
    col5.metric("Cost Saved (₹)", round(savings_cost, 2))
    col6.metric("Carbon Reduced (kg CO2)", round(savings_carbon, 2))

    st.divider()

    
    st.subheader(" Energy Category")

    if prediction > 5:
        st.error("High Energy Consumer ")
    elif prediction > 3:
        st.warning("Medium Energy Consumer ")
    else:
        st.success("Low Energy Consumer ")

    st.divider()

    
    st.subheader(" Energy Comparison")

    values = [prediction, optimized]
    labels = ["Current Usage", "Optimized Usage"]

    fig, ax = plt.subplots()
    ax.bar(labels, values)
    st.pyplot(fig)

    st.divider()

    

    st.subheader(" Smart 12-Month Projection")

    reduction_rate = st.slider(
        " Monthly Efficiency Improvement (%)",
        min_value=1,
        max_value=15,
        value=5
    ) / 100

    months = list(range(1, 13))

    current_projection = [prediction for _ in range(12)]
    optimized_projection = [prediction * ((1 - reduction_rate) ** i) for i in range(12)]

    fig_proj = go.Figure()

    fig_proj.add_trace(go.Scatter(
        x=months,
        y=current_projection,
        mode='lines',
        name='Current Trend'
    ))

    fig_proj.add_trace(go.Scatter(
        x=months,
        y=optimized_projection,
        mode='lines',
        name='Optimized Trend',
        fill='tonexty'
    ))

    fig_proj.update_layout(
        xaxis_title="Month",
        yaxis_title="Energy (kWh)"
    )

    st.plotly_chart(fig_proj, use_container_width=True)

    
    st.subheader(" Cost Projection")

    current_cost = [val * electricity_rate for val in current_projection]
    optimized_cost = [val * electricity_rate for val in optimized_projection]

    fig_cost = go.Figure()

    fig_cost.add_trace(go.Scatter(
        x=months,
        y=current_cost,
        mode='lines',
        name='Current Cost'
    ))

    fig_cost.add_trace(go.Scatter(
        x=months,
        y=optimized_cost,
        mode='lines',
        name='Optimized Cost',
        fill='tonexty'
    ))

    fig_cost.update_layout(
        xaxis_title="Month",
        yaxis_title="Cost (₹)"
    )

    st.plotly_chart(fig_cost, use_container_width=True)

    
    st.subheader(" Carbon & Environmental Impact")

    current_carbon = [val * emission_factor for val in current_projection]
    optimized_carbon = [val * emission_factor for val in optimized_projection]

    carbon_saved = sum(current_carbon) - sum(optimized_carbon)

    st.metric(" 1-Year Carbon Saved (kg CO2)", round(carbon_saved, 2))

    # 1 tree absorbs approx 21 kg CO2 per year
    trees_equivalent = carbon_saved / 21

    st.metric(" Equivalent Trees Planted", round(trees_equivalent, 1))

    st.divider()

    
    st.subheader("Download AI Report")

    report_data = {
        "Predicted Energy (kWh)": [round(prediction, 2)],
        "Estimated Cost (₹)": [round(cost, 2)],
        "Carbon Emission (kg CO2)": [round(carbon, 2)],
        "Energy Saved (kWh)": [round(savings_energy, 2)],
        "Cost Saved (₹)": [round(savings_cost, 2)],
        "Carbon Reduced (kg CO2)": [round(savings_carbon, 2)]
    }

    report_df = pd.DataFrame(report_data)

    st.download_button(
        label=" Download Report (CSV)",
        data=report_df.to_csv(index=False),
        file_name="green_ai_energy_report.csv",
        mime="text/csv"
    )

else:
    st.info("Adjust parameters in the sidebar and click 'Run AI Prediction'.")

st.divider()
st.caption("Green AI Internship Project | Energy Intelligence Platform | Built with Streamlit")