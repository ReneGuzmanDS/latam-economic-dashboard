import requests
import pandas as pd

def get_latam_data(indicator, country_code):
    """
    Fetches data from World Bank API for a specific indicator and country.
    Common Indicators: 
    - GDP Growth: NY.GDP.MKTP.KD.ZG
    - Inflation: FP.CPI.TOTL.ZG
    """
    url = f"https://api.worldbank.org/v2/country/{country_code}/indicator/{indicator}?format=json&per_page=50"
    
    try:
        response = requests.get(url)
        data = response.json()
        
        # World Bank API returns a list where index 1 is the actual data
        if len(data) > 1:
            records = data[1]
            df = pd.DataFrame(records)
            
            # Clean up the data
            df = df[['date', 'value']]
            df.columns = ['Year', 'Value']
            df['Year'] = df['Year'].astype(int)
            df = df.dropna().sort_values('Year')
            return df
        else:
            return pd.DataFrame()
    except Exception as e:
        print(f"Error fetching data: {e}")
        return pd.DataFrame()