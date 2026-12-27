# Movie Recommendation System

## What this project does

This project helps people discover movies they may enjoy. It analyzes movie
information and user ratings to create useful recommendations.

The project contains three different recommendation approaches:

1. **Popularity recommendations** — A general Top 10 list of highly rated and
   frequently rated movies.
2. **Content recommendations** — Movies with genres similar to a movie the
   user selects.
3. **Personalized recommendations** — Movies predicted to suit a user based on
   their past ratings and the behavior of similar movies.

The Streamlit app lets a user select a movie and receive 10 similar movie
suggestions.

## Why it matters

Online movie libraries can contain thousands of titles. A recommendation
system helps users:

- Find relevant movies more quickly
- Discover titles they may not have searched for
- Receive suggestions based on movie genres or rating patterns
- Explore recommendations without needing technical knowledge

## How the recommendation methods work

### 1. Popularity-based recommendations

The system combines:

- A movie's average rating
- The number of ratings received

This prevents a movie with only one excellent rating from appearing higher
than a well-liked movie with hundreds of ratings.

The final Top 10 is saved in:

```text
data/final/top_10_popularity.csv
```

### 2. Content-based recommendations

This method compares movie genres. For example, if a user selects
`Toy Story (1995)`, the system finds movies with similar genre combinations,
such as Adventure, Animation, Children, Comedy, and Fantasy.

The example recommendations are saved in:

```text
data/final/content_based_toy_story.csv
```

### 3. Item-based personalized recommendations

This method examines how users rated movies and identifies patterns between
movies. It predicts which unseen movies a user may rate highly.

The example recommendations for User 1 are saved in:

```text
data/final/item_based_user_1.csv
```

## Interactive Streamlit app

The app is located at:

```text
source/app.py
```

It uses the cleaned movie dataset to:

1. Display a searchable movie selection list
2. Compare the selected movie with every other movie
3. Return the 10 most similar movies
4. Display genres, release year, and similarity score

## Project files

```text
data/
  raw/          Original movie, rating, and tag datasets
  processed/    Cleaned datasets used by the notebooks and app
  final/        Final recommendation output files

notebook/
  01_data_auditing_preprocessing.ipynb
  02_exploratory_rating_analysis.ipynb
  03_popularity_based_recommender.ipynb
  04_similarity_based_recommenders.ipynb

source/
  app.py        Streamlit application

reports/
  figures/      Exploratory analysis charts

requirements.txt
README.md
```

## Run the app locally

Open a terminal in the project folder and run:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m streamlit run source/app.py
```

Then open the local address shown by Streamlit, usually:

```text
http://localhost:8501
```

## Deploy the app

The app can be deployed with **Streamlit Community Cloud**:

1. Push this repository to GitHub.
2. Open Streamlit Community Cloud.
3. Create a new app from this repository.
4. Select the `main` branch.
5. Set the main file to `source/app.py`.
6. Deploy the app.

## Data and methodology

The project uses the MovieLens dataset included in this repository. The data
was cleaned and prepared in the first notebook before recommendation models
were created.

The app uses **cosine similarity** to compare movie genre profiles. A higher
similarity score means the movies have more similar genre combinations.

## Project limitations

- Genre similarity does not consider plot, actors, director, or audience
  reviews.
- Personalized recommendations depend on the quality and quantity of
  available ratings.
- The app currently demonstrates the content-based approach.
- Recommendation quality should be evaluated with user feedback and
  additional offline metrics.

## For stakeholders

This repository demonstrates an end-to-end data project:

- Raw data inspection and cleaning
- Exploratory analysis
- Multiple recommendation approaches
- Final recommendation outputs
- An interactive user-facing application
- GitHub version control and cloud deployment readiness
