import sqlite3
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor

DB_NAME = "colognes.db"

def predict_future_price(cologne_id, days_ahead = 7):
    conn = sqlite3.connect(DB_NAME)
    query = """
        SELECT price, scraped_at
        FROM price_data
        WHERE cologne_id=?
        ORDER BY scraped_at ASC
    """
    df = pd.read_sql_query(query, conn, params=(cologne_id,))
    conn.close()

    if len(df) < 3:
        return None, "Not enough historical data points to train model (need 3+)."

    df['scraped_at'] = pd.to_datetime(df['scraped_at'])

    start_date = df['scraped_at'].min()
    df['days_elapsed'] = (df['scraped_at'] - start_date).dt.total_seconds() / (24*3600)

    X = df[['days_elapsed']]
    y = df['price']

    model = LinearRegression()
    model.fit(X, y)

    current_max_days = df['days_elapsed'].max()
    future_day = np.array([[current_max_days + days_ahead]])

    predicted_price = model.predict(future_day)[0]
    return round(predicted_price, 2), None