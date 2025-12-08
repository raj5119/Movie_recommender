import streamlit as st
import pickle
import requests

# ------------------------
# TMDB API
# ------------------------
import streamlit as st
API_KEY = st.secrets["API_KEY"]


def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={API_KEY}&language=en-US"
    response = requests.get(url)
    data = response.json()
    poster_path = data.get("poster_path")
    if poster_path:
        return "https://image.tmdb.org/t/p/w500" + poster_path
    return "https://via.placeholder.com/500x750?text=No+Image"

# ------------------------
# Recommendation Function
# ------------------------
def recommend(movie):
    movie_index = movies_df[movies_df['title'] == movie].index[0]
    distances = similarity[movie_index]

    movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    recommended_posters = []

    for i in movie_list:
        movie_id = movies_df.iloc[i[0]].movie_id
        recommended_movies.append(movies_df.iloc[i[0]].title)
        recommended_posters.append(fetch_poster(movie_id))

    return recommended_movies, recommended_posters

# ------------------------
# Load Data
# ------------------------
movies_df = pickle.load(open("movies.pkl", "rb"))
similarity = pickle.load(open("similarity.pkl", "rb"))

movie_list = movies_df["title"].values

# ------------------------
# Streamlit UI
# ------------------------
st.set_page_config(page_title="Movie Recommender", layout="wide")

# DARK BACKGROUND
st.markdown("""
    <style>
        .stApp {
            background-color: #0d0d0d;
        }
        .movie-title {
            color: white;
            text-align: center;
            margin-top: 8px;
            font-size: 16px;
            font-weight: 600;
        }
        .stTitle {
            text-align: center;
            color: white;
        }
    </style>
""", unsafe_allow_html=True)

st.title("🎬 Movie Recommender System")
st.markdown("### Select a movie to get similar recommendations")

selected_movie_name = st.selectbox("Choose a movie", movie_list)

if st.button("Recommend"):
    names, posters = recommend(selected_movie_name)

    cols = st.columns(5)
    for idx, col in enumerate(cols):
        with col:
            # <-- use_container_width replaces deprecated use_column_width
            st.image(posters[idx], use_container_width=True)
            st.markdown(f"<p class='movie-title'>{names[idx]}</p>", unsafe_allow_html=True)
