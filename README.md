# Fragrance Price Tracker & AI Forecaster

An end-to-end data pipeline and machine learning web application that tracks retail cologne prices from perfume.com, stores real-time data, and forecasts future price drops/rises.

---

## Features 

* **Web Scraping Engine:** Fetches live pricing and product attributes using 'curl_cffi' and 'BeautifulSoup'.
* **Relational Database:** Stores historical data records in SQLite for tracking previous trends and predicting future trends.
* **Interactive Dashboard:** Built with Streamlit and Plotly to display real-time pricing and historical trend charts.
* **AI Price Forecasting:** Uses Scikit-Learn ('LinearRegression') to predict 7-day price trends and offer reccomendations for buying/waiting.

---

## Tech Stack

* **Language:** Python
* **Frontend / Dashboard:** Streamlit, Plotly
* **Machine Learning:** Scikit-Learn, Pandas, NumPy
* **Data Storage:** SQLite
* **Web Scraping:** 'curl_cffi', BeautifulSoup4, 'lxml'

---

## How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git)
   cd YOUR_REPO_NAME