import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer, CountVectorizer
import streamlit as st

destinations = [{"title": "Paris", "description": "A romantic city known for its art, culture, and famous landmarks like the Eiffel Tower."}, 
                {"title": "Tokyo", "description": "A bustling metropolis known for its modern skyscrapers, historic temples, and delicious food."}, 
                {"title": "New York", "description": "A vibrant city known for its iconic skyline, Broadway shows, and diverse neighborhoods."}, 
                {"title": "Bali", "description": "A tropical paradise with stunning beaches, lush jungles, and a rich cultural heritage."}, 
                {"title": "Rome", "description": "An ancient city filled with historic landmarks like the Colosseum and the Vatican."},
                {"title": "Hawaii", "description": "Offers a diverse range of experiences, from vibrant city life to serene natural landscapes."},
                {"title":"Switzerland", "description":"stunning alpine scenery, charming villages, and vibrant cities"},
                {"title":"Austrailia", "description":"stunning beaches and vibrant cities to unique wildlife and natural wonders"},
                {"title": "Santorini", "description": "A picturesque Greek island famous for its whitewashed houses, blue-domed churches, and breathtaking sunsets."},
                {"title": "Barcelona", "description": "A vibrant city known for Gaudí’s unique architecture, Mediterranean beaches, and rich Catalan culture."},
                {"title": "Dubai", "description": "A luxury destination with futuristic skyscrapers, world-class shopping, desert safaris, and cultural heritage sites."},
                {"title": "Cape Town", "description": "A scenic coastal city with Table Mountain, beautiful beaches, and diverse cultural experiences."},
                {"title": "Machu Picchu", "description": "An ancient Incan citadel set high in the Andes Mountains, offering breathtaking views and rich history."},
                {"title": "Venice", "description": "A romantic city built on canals, known for gondola rides, Renaissance architecture, and world-class art."},
                {"title": "Iceland", "description": "A land of fire and ice, with dramatic landscapes, volcanoes, glaciers, waterfalls, and the Northern Lights."},
                {"title": "Bangkok", "description": "A bustling city blending ornate temples, vibrant street markets, and a dynamic food scene."},
                {"title": "Marrakech", "description": "A historic Moroccan city known for its bustling souks, stunning palaces, and colorful medinas."},
                {"title": "Prague", "description": "A fairy-tale city with medieval architecture, charming cobblestone streets, and a vibrant cultural scene."},
                {"title": "Austria", "description": "a blend of stunning natural landscapes, rich cultural experiences, and delicious cuisine. "}]

descriptions = [place["description"] for place in destinations]
titles = [title["title"] for title in destinations]

st.title("✈️ Vacation Reccomender")
st.write("Pick Your Favorite Destination Spot and I'll Suggest Similar Places.")

col1, col2 = st.columns([2, 1])
with col1:
    favorite = st.selectbox("Your favorite destination:", options=titles, index=0)
with col2:
    num_rec = st.number_input("How many recommendations?", min_value=1, max_value=10, value=3, step=1)


vectorizer = CountVectorizer()
vectors = (vectorizer.fit_transform(descriptions)).toarray()
similarity = cosine_similarity(vectors)
index = titles.index(favorite)
sim_scores = list(enumerate(similarity[index]))
sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)


recs = sim_scores[1: 1+ num_rec]
st.subheader(f"Top {num_rec} reccomendations for fans of **{favorite}**")
emoji_cycle = ["🏖️", "🌴", "✈️", "🗺️", "🏔️", "🏙️", "🌋", "🏝️", "🏜️", "🕌"]

for n, (i, score) in enumerate(recs, start=1):
    score = score * 100
    st.write(f"{emoji_cycle[(n-1) % len(emoji_cycle)]} **{n} {titles[i]}** - similarity: {score:.0f}")