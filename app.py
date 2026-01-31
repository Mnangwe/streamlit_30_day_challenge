import streamlit as st

st.header('st.checkbox')

st.write('What would you like to order?')

icecream = st.checkbox('Ice cream')
coffee = st.checkbox('Coffee')
cola = st.checkbox('Cola')

if icecream:
    st.write("Great! Here's some more 🍦")
elif coffee:
    st.write("Okay, here's some coffee ☕")
elif cola:
    st.write("Here you go 🥤")
