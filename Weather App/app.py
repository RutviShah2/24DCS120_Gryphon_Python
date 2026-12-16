import streamlit as st
import requests

st.set_page_config(page_title="Weather App",page_icon="😊")

st.title("Weather App ⛅")

st.write("Enter the city name and click the button to fetch Weather Data")

city = st.text_input("Enter the city name")

API_URL= f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid=55858a37bab1bae7e4ff3ccf26eec94c&units=metric"

if(st.button("Fetch Weather Data")):
    response = requests.get(API_URL)
    data = response.json()
    print(data)
