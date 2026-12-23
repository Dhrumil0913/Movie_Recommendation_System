import pickle
import streamlit as st
import requests

# =====================================================
# TMDB SETTINGS
# =====================================================
API_KEY = "8265bd1679663a7ea12ac168da84d2e8"
BASE_IMG_URL = "https://image.tmdb.org/t/p/w500"
PLACEHOLDER_IMG = "https://via.placeholder.com/500x750?text=No+Poster"

HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json"
}


# =====================================================
# IMDb -> TMDB CONVERTER
# =====================================================
def imdb_to_tmdb(imdb_id):
    try:
        url = f"https://api.themoviedb.org/3/find/{imdb_id}?api_key={API_KEY}&external_source=imdb_id"
        data = requests.get(url, headers=HEADERS, timeout=10).json()

        if len(data.get('movie_results', [])) == 0:
            return None

        return data['movie_results'][0]['id']

    except Exception:
        return None


# =====================================================
# FETCH POSTER USING TMDB ID
# =====================================================
def fetch_poster_from_tmdb(tmdb_id):
    try:
        url = f"https://api.themoviedb.org/3/movie/{tmdb_id}?api_key={API_KEY}&language=en-US"
        data = requests.get(url, headers=HEADERS, timeout=10).json()

        poster_path = data.get('poster_path')

        if poster_path is None:
            return PLACEHOLDER_IMG

        return BASE_IMG_URL + poster_path

    except Exception:
        return PLACEHOLDER_IMG


# =====================================================
# UNIVERSAL POSTER FUNCTION
# (Accepts IMDb OR TMDB id)
# =====================================================
def fetch_poster(movie_id):

    if movie_id is None:
        return PLACEHOLDER_IMG

    movie_id = str(movie_id)

    # IMDb ID case
    if movie_id.startswith("tt"):
        tmdb_id = imdb_to_tmdb(movie_id)

        if tmdb_id is None:
            return PLACEHOLDER_IMG

        return fetch_poster_from_tmdb(tmdb_id)

    # TMDB ID case
    else:
        return fetch_poster_from_tmdb(movie_id)


# =====================================================
# RECOMMENDATION FUNCTION
# =====================================================
def recommend(movie):

    index = movies[movies['title'] == movie].index[0]
    distances = sorted(
        list(enumerate(similarity[index])),
        reverse=True,
        key=lambda x: x[1]
    )

    recommended_movie_names = []
    recommended_movie_posters = []

    for i in distances[1:6]:

        movie_id = movies.iloc[i[0]].movie_id
        recommended_movie_names.append(movies.iloc[i[0]].title)

        poster = fetch_poster(movie_id)
        recommended_movie_posters.append(poster)

    return recommended_movie_names, recommended_movie_posters


# =====================================================
# STREAMLIT UI
# =====================================================
st.header('🎬 Movie Recommender System')

movies = pickle.load(open('movie_list.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

movie_list = movies['title'].values

selected_movie = st.selectbox(
    "Type or select a movie from the dropdown",
    movie_list
)

# =====================================================
# SHOW RECOMMENDATIONS
# =====================================================
if st.button('Show Recommendation'):

    names, posters = recommend(selected_movie)

    cols = st.columns(5)

    for i in range(5):
        with cols[i]:

            # Movie title (fixed height + centered)
            st.markdown(
                f"""
                <div style="
                    height:60px;
                    text-align:center;
                    font-weight:bold;
                    display:flex;
                    align-items:center;
                    justify-content:center;
                ">
                    {names[i]}
                </div>
                """,
                unsafe_allow_html=True
            )

            # Poster image (same width)
            st.image(posters[i], use_container_width=True)
