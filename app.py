
import requests
import streamlit as st
from dotenv import load_dotenv
import os

st.set_page_config(page_title="Weather App",page_icon="☀️",layout="wide",initial_sidebar_state="expanded")
    
load_dotenv()

API_KEY = os.getenv()("WEATHER_API_KEY")

st.title("Weather App🌥️")   

st.write("Enter the city name and click the button to get the weather information.")

city = st.text_input("City Name", key="city_name")

API_URL = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

if(st.button("Fetch weather Data")):
    response = requests.get(API_URL)
    if(response.status_code==200):
        data = response.json() # used to pass the data in json format
        
        temperature = data['main']['temp']
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']
        weather = data['weather'][0]['description']
        city = data['name']
        country = data['sys']['country'] 

        st.subheader(f"Weather Information for {city}, {country}")

        col1, col2 = st.columns(2)
        col3, col4 = st.columns(2)
        col1.metric('Temperature', f'🌡️{temperature}°C')
        col2.metric('Humidity', f'💧{humidity}%')
        col3.metric('Wind Speed', f'🍃{wind_speed} m/s')
        col4.metric('Weather', f'🌨️{weather}')
       

    else:
        st.error("City not found. Please enter a valid city name.")  
