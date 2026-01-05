import streamlit as st
import plotly.express as px
from data.worldbank import get_latam_data
from data.forecaster import generate_forecast

st.set_page_config(page_title="LatAm Economic Dashboard", layout="wide")

# Sidebar
st.sidebar.title("Configuration")
countries = {
    "Mexico": "MX",
    "Brazil": "BR",
    "Colombia": "CO",
    "Dominican Republic": "DO",
    "Argentina": "AR"
}
selected_country_name = st.sidebar.selectbox("Select Country", list(countries.keys()))
country_code = countries[selected_country_name]

# Indicator Selection
indicators = {
    "GDP Growth (%)": "NY.GDP.MKTP.KD.ZG",
    "Inflation (%)": "FP.CPI.TOTL.ZG",
    "Remittances (USD)": "BX.TRF.PWKR.CD.DT"
}
selected_indicator_name = st.sidebar.selectbox("Select Indicator", list(indicators.keys()))
indicator_code = indicators[selected_indicator_name]

# Main Content
st.title(f"🌎 {selected_country_name}: {selected_indicator_name}")

with st.spinner('Fetching data from World Bank...'):
    df = get_latam_data(indicator_code, country_code)

if not df.empty:
    # Create the Chart
    fig = px.line(df, x="Year", y="Value", 
                 title=f"{selected_indicator_name} over time",
                 markers=True)
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Show the raw data in a table
    with st.expander("View Raw Data"):
        st.write(df)
else:
    st.error("Could not fetch data. Please try another indicator or country.")
    

    # --- Insights Section ---
st.subheader("📊 Quick Insights")
latest_val = df['Value'].iloc[-1]
prev_val = df['Value'].iloc[-2]
delta = latest_val - prev_val

col1, col2 = st.columns(2)
col1.metric(label=f"Latest {selected_indicator_name}", 
            value=f"{latest_val:.2f}", 
            delta=f"{delta:.2f}")

if delta > 0:
    st.write(f"📈 The {selected_indicator_name} for {selected_country_name} is currently **trending upward** compared to the previous year.")
else:
    st.write(f"📉 The {selected_indicator_name} for {selected_country_name} has **decreased** relative to the previous year.")

    # --- Forecasting Section ---
st.divider()
st.subheader("🚀 AI Economic Forecast")

if st.button("Generate 2-Year Forecast"):
    if not df.empty:
        with st.spinner('Calculating trends...'):
            model, forecast = generate_forecast(df, periods=2)
            
            # Create a combined chart
            fig_forecast = px.line(forecast, x='ds', y='yhat', 
                                  title="Projected Trend (Next 2 Years)",
                                  labels={'ds': 'Year', 'yhat': 'Predicted Value'})
            
            # Add a shaded area for confidence intervals
            fig_forecast.add_scatter(x=forecast['ds'], y=forecast['yhat_upper'], fill=None, mode='lines', line_color='rgba(0,0,0,0)', showlegend=False)
            fig_forecast.add_scatter(x=forecast['ds'], y=forecast['yhat_lower'], fill='tonexty', mode='lines', line_color='rgba(0,0,0,0)', name='Confidence Interval')
            
            st.plotly_chart(fig_forecast, use_container_width=True)
            st.info("Note: This forecast is based on historical World Bank data patterns.")
    else:
        st.warning("Please fetch data first.")