import streamlit as st
import random as rand

def display_random_number():
    st.write(str(rand.randint(1, 10)))

st.title("The Awesome Number Generator")

if st.button("Random Number!"):
    display_random_number()