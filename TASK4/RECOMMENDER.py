import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

df = pd.read_csv("IMDB-Movie-Dataset(2023-1951).csv")
df = df[['movie_name', 'genre', 'director', 'cast', 'overview']]

for col in ['genre', 'director', 'cast', 'overview']:
    df[col] = df[col].fillna("")

df['movie_name_lower'] = df['movie_name'].str.lower()
df['combined_text'] = ( df['genre'] + " " + df['director'] + " " + df['cast'] + " " + df['overview']).str.lower()

vectorizer = TfidfVectorizer(stop_words='english')
text_matrix = vectorizer.fit_transform(df['combined_text'])
similarity_matrix = cosine_similarity(text_matrix)

def find_movie_index(user_input):
    user_input = user_input.lower()

    exact_match = df[df['movie_name_lower'] == user_input]
    if not exact_match.empty:
        return exact_match.index[0]

    partial_match = df[df['movie_name_lower'].str.contains(user_input)]
    if not partial_match.empty:
        return partial_match.index[0]

    return None

def recommend_by_movie(movie_input, top_n=5):
    index = find_movie_index(movie_input)

    if index is None:
        print("Movie not found. Please try another name.")
        return

    movie_title = df.loc[index, 'movie_name']
    scores = list(enumerate(similarity_matrix[index]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    print(f"\nMovies similar to '{movie_title}':")
    count = 0
    for item in scores:
        if count == top_n:
            break
        if item[0] != index:
            print(df.iloc[item[0]]['movie_name'])
            count += 1

def recommend_by_preference(genre="", actor="", director="", top_n=5):
    user_profile = (genre + " " + actor + " " + director).lower()
    user_vector = vectorizer.transform([user_profile])

    scores = cosine_similarity(user_vector, text_matrix)[0]
    top_indices = scores.argsort()[::-1][:top_n]

    print("\nMovies matching your preferences:")
    for idx in top_indices:
        print(df.iloc[idx]['movie_name'])

print("MOVIE RECOMMENDATION SYSTEM")
print("1. Recommend based on movie name")
print("2. Recommend based on genre / actor / director")
choice = input("Enter choice (1 or 2): ")

if choice == "1":
    name = input("Enter movie name (full or partial): ")
    recommend_by_movie(name)
elif choice == "2":
    print("Enter preferences (leave blank if not required)")
    g = input("Genre: ")
    a = input("Actor: ")
    d = input("Director: ")
    recommend_by_preference(g, a, d)
else:
    print("Invalid choice. Please restart the program.")
