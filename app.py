import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px
from scraper import scrape_url
from ml_model import predict_future_price

st.set_page_config(
    page_title='Fragrance Price Tracker',
    page_icon='🧴',
    layout='wide',
    initial_sidebar_state='expanded'
)

DB_NAME = 'colognes.db'

def get_all_colognes():
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql_query("SELECT * FROM colognes", conn)
    conn.close()
    return df

def get_price_history(cologne_id):
    conn = sqlite3.connect(DB_NAME)
    query = """
        SELECT price, scraped_at
        FROM price_data
        WHERE cologne_id = ?
        ORDER BY scraped_at ASC
    """
    df = pd.read_sql_query(query, conn, params=(cologne_id,))
    conn.close()
    return df

st.sidebar.title('🧴 Fragrance Engine')
st.sidebar.markdown('---')
st.sidebar.subheader('Add New Product')
input_url = st.sidebar.text_input('Perfume.com URL:', placeholder='https://www.perfume.com/...')

if st.sidebar.button('➕ Scrape & Track', use_container_width=True):
    if input_url.strip():
        with st.sidebar.status("Scraping webpage...", expanded=True) as status:
            try:
                scrape_url(input_url.strip())
                status.update(label='Sucessfully Scraped & Saved!', state='complete')
                st.sidebar.success("Database Updated!")
                st.rerun()
            except Exception as e:
                status.update(label='Scraping Failed', state='error')
                st.sidebar.error(f'Error: {e}')
    else:
        st.sidebar.warning('Please enter a valid product URL.')

st.title('📊 Fragrance Price Analytics')
st.caption('Real-time time-series pricing data scraped from e-commerce platforms.')

colognes_df = get_all_colognes()

if colognes_df.empty:
    st.info("❗️ No fragrances currently in the database! Enter a URL in the sidebar to start tracking.")
else:
    colognes_df['display_label'] = colognes_df['brand'] + ' - ' + colognes_df['designer']

    col_select, col_kpi1, col_kpi2, col_kpi3 = st.columns([2, 1, 1, 1])

    with col_select:
        selected_label = st.selectbox(
            "Select Tracked Product:",
            options=colognes_df['display_label'].tolist()
        )

        selected_item = colognes_df[colognes_df['display_label'] == selected_label].iloc[0]
        selected_id = int(selected_item['id'])

    price_df = get_price_history(selected_id)

    if not price_df.empty:
        price_df['scraped_at'] = pd.to_datetime(price_df['scraped_at'])

        latest_price = price_df['price'].iloc[-1]
        lowest_price =  price_df['price'].min()
        highest_price = price_df['price'].max()

        with col_kpi1:
            st.metric(label="Current Price", value=f'${latest_price: .2f}')
        with col_kpi2:
            st.metric(label="Historical Low", value=f"${lowest_price:.2f}")
        with col_kpi3:
            st.metric(label="Historical High", value=f"${highest_price:.2f}")

        st.markdown("---")
        st.subheader("🔮 AI Price Forecast")

        predicted_price, err = predict_future_price(selected_id, days_ahead=7)

        if err:
            st.info(f"𝚒 {err}")
        else:
            col_pred1, col_pred2 = st.columns([1, 2])

            with col_pred1:
                price_delta = round(predicted_price - latest_price, 2)
                st.metric(
                    label="7-Day Predicted Price",
                    value=f"${predicted_price:.2f}",
                    delta=f"${price_delta:.2f}",
                    delta_color="inverse"
                )

            with col_pred2:
                if predicted_price < latest_price:
                    st.success('🎯 **Buying Recommendation:** Price is predicted to drop! Consider waiting.')
                else:
                    st.warning("📈 **Buying Recommendation:** Price is holding firm or trending upwards.")

        st.markdown('---')
        st.subheader(f"📈 Price History: {selected_item['brand']}")
        st.write(f"**Designer:** {selected_item['designer']} | **Concentration:** {selected_item['concentration']}")

        fig = px.line(
            price_df,
            x='scraped_at',
            y='price',
            markers=True,
            labels={'scraped_at': 'Timestamp', 'price': 'Price ($USD)'}
        )

        fig.update_traces(line_color='#2563EB', line_width=3, marker_size=7)
        fig.update_layout(
            hovermode='x unified',
            margin=dict(l=10, r=10, t=20, b=10),
            height=400
        )

        st.plotly_chart(fig, use_container_width=True)

        with st.expander("📄 View Raw SQLite Records"):
            st.dataframe(price_df, use_container_width=True)
    else:
        st.warning("No price logs found for this item yet.")