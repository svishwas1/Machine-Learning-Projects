import pickle 
import streamlit as st
import numpy

with open("sponge_bob.pkl", "rb") as file:
    model = pickle.load(file)

area = st.number_input("(10-1000)", 10, 1000, 250, 1)

 = st.number_input("(10-1000)", 10, 1000, 250, 1)
