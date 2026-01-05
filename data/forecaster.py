from prophet import Prophet
import pandas as pd

def generate_forecast(df, periods=2):
    """
    Takes a dataframe with 'Year' and 'Value', 
    returns a forecast.
    """
    # Prophet requires columns named 'ds' (date) and 'y' (value)
    prep_df = df.copy()
    prep_df['ds'] = pd.to_datetime(prep_df['Year'], format='%Y')
    prep_df['y'] = prep_df['Value']
    
    # Initialize and fit the model
    model = Prophet(yearly_seasonality=True, interval_width=0.95)
    model.fit(prep_df)
    
    # Create future dates (periods=2 for 2 years)
    future = model.make_future_dataframe(periods=periods, freq='YE')
    forecast = model.predict(future)
    
    return model, forecast