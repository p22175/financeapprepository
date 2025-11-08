import yfinance as yf
import streamlit as st
import google.generativeai

# Ρύθμιση του Google Generative AI με το API Key
# Βεβαιωθείτε ότι το GOOGLE_API_KEY έχει οριστεί στα st.secrets
google.generativeai.configure(api_key=st.secrets["GOOGLE_API_KEY"])

def get_stock_data(ticker, start_date='2024-01-01', end_date='2024-02-01'):
    data = yf.download(ticker, start=start_date, end=end_date)
    return data

st.title('Interactive Financial Market Analysis')

st.sidebar.header('User Input Options')
selected_stock = st.sidebar.text_input('Enter Stock Ticker 1', 'AAPL').upper()
selected_stock2 = st.sidebar.text_input('Enter Stock Ticker 2', 'GOOGL').upper()

# Ανάκτηση δεδομένων
stock_data = get_stock_data(selected_stock)
stock_data2 = get_stock_data(selected_stock2)

col1, col2 = st.columns(2)

with col1:
    st.subheader(f"Displaying data for: {selected_stock}")
    st.write(stock_data)
    chart_type = st.sidebar.selectbox(f'Select Chart Type for {selected_stock}', ['Line', 'Bar'])
    if chart_type == 'Line':
        st.line_chart(stock_data['Close'])
    elif chart_type == 'Bar':
        st.bar_chart(stock_data['Close'])
with col2:
    st.subheader(f"Displaying data for: {selected_stock2}")
    st.write(stock_data2)
    chart_type2 = st.sidebar.selectbox(f'Select Chart Type for {selected_stock2}', ['Line', 'Bar'])
    # Διορθώθηκε η χρήση του stock_data2
    if chart_type2 == 'Bar':
        st.bar_chart(stock_data2['Close'])
    elif chart_type2 == 'Line':
        st.line_chart(stock_data2['Close'])

if st.button('Comparative Performance'):
    # Δημιουργία του μοντέλου Gemini
    model = google.generativeai.GenerativeModel("gemini-2.0-flash") # Επίλεξε το κατάλληλο μοντέλο

    # Καλέστε το Gemini API
    try:
        response = model.generate_content(
            [
                # Οδηγίες για το "system" ενσωματωμένες στο user prompt
                {"role": "user", "parts": ["You are a financial assistant that will retrieve two tables of financial market data and will summarize the comparative performance in text, in full detail with highlights for each stock and also a conclusion with a markdown output. BE VERY STRICT ON YOUR OUTPUT"]},
                {"role": "user", "parts": [f"This is the {selected_stock} stock data : {stock_data}, this is {selected_stock2} stock data: {stock_data2}"]}
            ]
        )
        st.markdown("### Comparative Performance Analysis:")
        st.write(response.text) # Σωστός τρόπος πρόσβασης στο κείμενο της απάντησης
    except Exception as e:
        st.error(f"Error generating comparative performance: {e}")
        st.info("Please ensure your GOOGLE_API_KEY is correctly set in .streamlit/secrets.toml or Streamlit Cloud secrets.")