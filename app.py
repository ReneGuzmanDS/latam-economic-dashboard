import streamlit as st
import plotly.express as px
from data.worldbank import get_latam_data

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