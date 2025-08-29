import streamlit as st
import plotly.express as px
import pandas as pd
from backend import get_data

st.title("Weather Forecast for the next days")
place = st.text_input("Place:")
days = st.slider("Forecast days:", min_value=1, max_value=5,
                 help="Select a number for a day")
option = st.selectbox("Select data to view:", ("Sky", "Temperature"))

st.subheader(f"{option} for the next {days} days in {place}")

if place:
    filtered_data = get_data(place, days)

    if option == "Temperature":
        temperatures = [item["main"]["temp"] /10 for item in filtered_data]
        dates = [item["dt_txt"]for item in filtered_data]
        figure = px.line(x=dates, y=temperatures,
                         labels={"x": "date", "y": "temperature"})
        st.plotly_chart(figure)

    if option == "Sky":
        images = {"Clear": "images/clear.png", "Clouds": "images/cloud.png",
                  "Rain": "images/rain.png", "Snow": "images/snow.png"}
        sky_conditions = [item["weather"][0]["main"] for item in filtered_data]
        image_paths = [images[condition] for condition in sky_conditions]
        st.image(image_paths, width=115)





