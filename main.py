import streamlit as st
import plotly.express as px
import pandas as pd
from backend import get_data

st.title("Weather Forecast for the next days")
place = st.text_input("Place:")
days = st.slider("Forecast days:", min_value=1, max_value=5,
                 help="Select a number for a day")
option = st.selectbox("Select data to view:", ("Sky", "Temperature"))

data = get_data(place, days, option)

st.subheader(f"{option} for the next {days} days in {place}")

dates = ["2020-01-01", "2020-01-02", "2020-01-03"]
temperatures = [10, 11, 13]
temperatures = [days * i for i in temperatures]


figure = px.line(x=dates, y=temperatures, labels={"x": "dates", "y": "temperatures" })
st.plotly_chart(figure)