from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import requests

app = Flask(__name__)
CORS(app)

# Load data
movies = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

# Fetch poster
def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US"
    data = requests.get(url).json()
    return "https://image.tmdb.org/t/p/w500/" + data['poster_path']

# Recommend
def recommend(movie):
    if movie not in movies['title'].values:
        return [{"title": "Movie not found", "poster": ""}]

    index = movies[movies['title'] == movie].index[0]
    distances = sorted(list(enumerate(similarity[index])), key=lambda x: x[1], reverse=True)
    results = []
    for i in distances[1:6]:
        movie_id = movies.iloc[i[0]].movie_id
        results.append({
            "title": movies.iloc[i[0]].title,
            "poster": fetch_poster(movie_id)
        })

    return results

@app.route("/recommend", methods=["POST"])
def recommend_movies():
    data = request.get_json()
    return jsonify(recommend(data.get("movie", "")))

@app.route("/movies", methods=["GET"])
def get_movies():
    return jsonify(movies['title'].tolist())

if __name__ == "__main__":
    app.run(debug=True)