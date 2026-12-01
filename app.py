import streamlit as st
import pickle 
import pandas as pd

movies_dict = pickle.load(open('movie_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)
similarity = pickle.load(open('similarity.pkl', 'rb'))

st.title("Movies Recommender System")

def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    moives_list = sorted(list(enumerate(distances)), reverse=True, key= lambda x:x[1])[1:6]

    recommended_movie = []
    for i in moives_list:
       recommended_movie.append(movies.iloc[i[0]].title)
            
    return recommended_movie

selected_movie_name = st.selectbox(
    "Enter Movie Name :",
    movies['title'].values
)

if st.button('Recommend'):
    recommendation = recommend(selected_movie_name)
    for i in recommendation:
        st.write(i)