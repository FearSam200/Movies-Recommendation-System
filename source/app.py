from pathlib import Path

import pandas as pd
import streamlit as st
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
    similarity_matrix = cosine_similarity(genre_matrix)

    return movies, similarity_matrix


st.set_page_config(
    page_title="Movie Recommender",
    page_icon="🎬",
    layout="wide",
)

st.title("🎬 Movie Recommendation System")
st.write("Choose a movie to receive 10 similar recommendations.")

movies, similarity_matrix = load_recommender()

selected_title = st.selectbox(
    "Select a movie",
    options=sorted(movies["title"].unique()),
)

selected_index = movies.index[movies["title"] == selected_title][0]

scores = pd.Series(
    similarity_matrix[selected_index],
    index=movies.index,
)

scores = scores.drop(selected_index)
top_indices = scores.sort_values(ascending=False).head(10).index

recommendations = movies.loc[top_indices].copy()
recommendations["similarity"] = scores.loc[top_indices].values
recommendations["similarity"] = recommendations["similarity"].round(3)

st.subheader(f"10 movies similar to {selected_title}")

st.dataframe(
    recommendations[
        ["title", "genres", "release_year", "similarity"]
    ],
    hide_index=True,
    use_container_width=True,
)