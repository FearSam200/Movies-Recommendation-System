import os
import re
from pathlib import Path

import pandas as pd
import requests
import streamlit as st
from streamlit.errors import StreamlitSecretNotFoundError
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity


@st.cache_data
def load_recommender():
    project_dir = Path(__file__).resolve().parent.parent
    movies_path = project_dir / "data" / "processed" / "movies_clean.csv"

    movies = pd.read_csv(movies_path)
    movies["genres"] = movies["genres"].fillna("")

    vectorizer = CountVectorizer(
        tokenizer=lambda genres: genres.split("|"),
        token_pattern=None,
        lowercase=False,
    )

    genre_matrix = vectorizer.fit_transform(movies["genres"])
    return movies, genre_matrix


@st.cache_data(ttl="7d", show_spinner=False)
def get_poster_url(movie_title, release_year, api_key):
    clean_title = re.sub(r"\s*\(\d{4}\)\s*$", "", movie_title)
    try:
        response = requests.get(
            "https://api.themoviedb.org/3/search/movie",
            params={
                "api_key": api_key,
                "query": clean_title,
                "year": int(release_year),
                "include_adult": "false",
            },
            timeout=10,
        )
        response.raise_for_status()
        results = response.json().get("results", [])
    except requests.RequestException:
        return None

    if not results:
        return None

    poster_path = results[0].get("poster_path")
    if not poster_path:
        return None

    return f"https://image.tmdb.org/t/p/w342{poster_path}"


st.set_page_config(
    page_title="Movie Recommender",
    page_icon="🎬",
    layout="wide",
)

st.title("🎬 Movie Recommendation System")
st.write("Choose a movie to receive 10 similar recommendations.")

movies, genre_matrix = load_recommender()

selected_title = st.selectbox(
    "Select a movie",
    options=sorted(movies["title"].unique()),
)

selected_index = movies.index[movies["title"] == selected_title][0]

similarity_scores = cosine_similarity(
    genre_matrix[selected_index],
    genre_matrix,
).ravel()

scores = pd.Series(similarity_scores, index=movies.index)

scores = scores.drop(selected_index)
top_indices = scores.sort_values(ascending=False).head(10).index

recommendations = movies.loc[top_indices].copy()
recommendations["similarity"] = scores.loc[top_indices].values
recommendations["similarity"] = recommendations["similarity"].round(3)

st.subheader(f"10 movies similar to {selected_title}")

try:
    tmdb_api_key = st.secrets.get("TMDB_API_KEY")
except StreamlitSecretNotFoundError:
    tmdb_api_key = None

tmdb_api_key = tmdb_api_key or os.getenv("TMDB_API_KEY")

if not tmdb_api_key:
    st.warning(
        "Add your TMDB_API_KEY to Streamlit secrets to show movie posters."
    )

for row_start in range(0, len(recommendations), 5):
    columns = st.columns(5)
    row_movies = recommendations.iloc[row_start:row_start + 5]

    for column, (_, movie) in zip(columns, row_movies.iterrows()):
        with column:
            poster_url = None
            if tmdb_api_key:
                poster_url = get_poster_url(
                    movie["title"],
                    movie["release_year"],
                    tmdb_api_key,
                )

            if poster_url:
                st.image(poster_url, width="stretch")
            else:
                st.info("Poster unavailable")

            st.markdown(f"**{movie['title']}**")
            st.caption(
                f"{movie['release_year']:.0f} · "
                f"Similarity: {movie['similarity']:.3f}"
            )
            st.caption(movie["genres"].replace("|", " · "))
