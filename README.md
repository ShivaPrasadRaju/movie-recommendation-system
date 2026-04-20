# Movie Recommendation System

A content-based movie recommender built with a Flask backend and a vanilla HTML/JS frontend. You search for a movie you like, and it gives you 5 similar movies along with their posters fetched from the TMDB API.

![Movie Recommender System]
<img width="1919" height="828" alt="image" src="https://github.com/user-attachments/assets/15b293bc-bf98-411f-a66b-d9552c3e5316" />

## How it works

### The Approach
The system uses a content-based filtering algorithm. It recommends movies by comparing the metadata of the movies (like genres, overview, cast, and crew) rather than relying on user collaborative history. 

When you select a movie, the backend queries a pre-computed similarity matrix to find the top 5 closest movies. It then hits the TMDB API to pull in the official movie posters dynamically before sending the payload to the UI.

### Vectorization
To figure out if two movies are similar, we use text vectorization:
1. **Tags Generation:** We merge important movie attributes (cast, director, genres, keywords, overview) into a single "tags" string for each movie.
2. **Vectorization:** Machine learning models deal with numbers, not words. We use a vectorizer (like `CountVectorizer` or `TF-IDF`) to convert the text tags into numerical vectors. This maps every movie as a coordinate point in a high-dimensional space based on its word frequencies.
3. **Cosine Similarity:** We measure the mathematical distance between any two movies by calculating the cosine angle between their vectors. A smaller angle (closer to 0) means the movies are very similar. The script does this for all pairs and stores the result in `similarity.pkl` to keep API lookups fast.

## Running locally

Make sure you have the pre-trained `movies.pkl` and `similarity.pkl` files in your project root before starting.

1. Install dependencies:
   ```bash
   pip install flask flask-cors requests
   ```
2. Start the backend:
   ```bash
   python app.py
   ```
3. Open `index.html` directly in your browser.
