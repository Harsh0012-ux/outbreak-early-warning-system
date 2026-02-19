from prophet import Prophet
import pandas as pd

def forecast_cases(filtered_df):

    df_prophet = filtered_df[["date", "cases"]].rename(
        columns={"date": "ds", "cases": "y"}
    )

    model = Prophet(daily_seasonality=True)
    model.fit(df_prophet)

    future = model.make_future_dataframe(periods=2)
    forecast = model.predict(future)

    return forecast

    