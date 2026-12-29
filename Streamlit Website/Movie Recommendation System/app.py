import streamlit as st
import pickle
import joblib

import nltk
import sklearn
import pandas as pd

st.title("Movie Recommendation System")

with open("movies.pickle", 'rb') as m:
    movies = pickle.load(m)

similarity = joblib.load("similarity.joblib")

movie_name =movies['title'].values

name_movie=st.selectbox("Enter the Movie Name", movie_name)

def recommend(name_movie): 
    movie_index = movies[movies['title']==name_movie].index[0]
    recommendations = similarity[movie_index]
    movie_list = sorted(enumerate(recommendations), reverse=True, key=lambda x:x[1])[1:6]

    recommened_movie = []
    # now for showing name of movie 
    for i in movie_list:
        recommened_movie.append(movies.iloc[i[0]].title)
    return recommened_movie


if st.button("Recommend"):
    r = recommend(name_movie)
    st.write("The Recommended Movies are :")

    for i in r:
        st.write(i)