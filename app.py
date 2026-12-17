import streamlit as st
import requests
from dotenv import load_dotenv
import os

st.set_page_config(page_title='weather App',page_icon='⛅')

load_dotenv()
API_KEY = os.getenv('WEATHER_API_KEY') 

st.title('Weather App ⛅')

st.write('Enter the city name and click the button to fetch the Weather Data')

city = st.text_input('Enter the city name').strip()

API_URL = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

if(st.button('Fetch Weather Data') == True):
    response = requests.get(API_URL)
    if(response.status_code == 200):
        data = response.json()
        st.success('Weather Data Fetched Successfully')

        # Fetch the weather data details in variables
        temperature = data['main']['temp']
        humidity = data['main']['humidity']
        wind_speed  = data['wind']['speed']
        weather = data['weather'][0]['main']
        name = data['name']
        country = data['sys']['country']

        st.subheader(f'Weather for {name}, {country}')

        col1, col2 = st.columns(2)
        col3,col4 = st.columns(2)
        col1.metric('Temperature',f'🌡️{temperature}°C')
        col2.metric('Humidity',f'💦{humidity}%')
        col3.metric('Wind Speed',f'🍃{wind_speed}m/s')
        col4.metric('Weather',f'⛅{weather}')
    else:
        st.error('Invalid City Name')

    
