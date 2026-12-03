import streamlit
import pickle
import numpy as np

with open("project_building6", "rb") as file:
    model = pickle.load(file)

leaf_size = streamlit.selectbox("Leaf Size", [1, 2, 3])
color = streamlit.selectbox("Flower Color", [1, 2, 3])
height = streamlit.selectbox("Flower Height", [1, 2, 3])

if streamlit.button("Predict"):
    user_input = np.array([[leaf_size, color, height]])
    streamlit.success(model.predict(user_input)[0])
