import pandas as pd
from textblob import TextBlob
from colorama import init, Fore, Style

# Initialize colorama
init(autoreset=True)

# Load dataset
try:
    df = pd.read_csv("imdb_top_1000.csv")
except FileNotFoundError:
    print(Fore.RED + "Error: imdb_top_1000.csv not found!")
    exit()

# Get all unique genres
genres = sorted(set(
    genre.strip()
    for row in df["Genre"].dropna()
    for genre in row.split(",")
))

# Title
print(Fore.CYAN + Style.BRIGHT + "\n🎬 IMDb Movie Recommendation System 🎬")
print(Fore.YELLOW + "=" * 40)

# Display genres
print(Fore.GREEN + "\nAvailable Genres:")
for i, genre in enumerate(genres, 1):
    print(Fore.MAGENTA + f"{i}. {genre}")

# Choose genre
while True:
    try:
        choice = int(input(Fore.CYAN + "\nChoose a genre number: "))
        if 1 <= choice <= len(genres):
            break
        else:
            print(Fore.RED + "Please enter a valid genre number.")
    except ValueError:
        print(Fore.RED + "Please enter a number.")

selected_genre = genres[choice - 1]

# Other inputs
mood = input(Fore.BLUE + "How are you feeling today? ")
rating = float(input(Fore.BLUE + "Enter minimum IMDb rating: "))

# Mood analysis
mood_polarity = TextBlob(mood).sentiment.polarity

# Filter movies
movies = df[
    (df["Genre"].str.contains(selected_genre, case=False, na=False))
    & (df["IMDB_Rating"] >= rating)
]

print(
    Fore.YELLOW
    + Style.BRIGHT
    + f"\n🎥 Top 5 {selected_genre} Movies Matching Your Mood:\n"
)

count = 0

for _, row in movies.iterrows():
    overview = str(row["Overview"])
    movie_polarity = TextBlob(overview).sentiment.polarity

    if mood_polarity >= 0 and movie_polarity >= 0:
        print(
            Fore.GREEN
            + f"🎬 {row['Series_Title']}"
            + Fore.CYAN
            + f" | IMDb Rating: {row['IMDB_Rating']}"
        )
        count += 1

    elif mood_polarity < 0 and movie_polarity < 0:
        print(
            Fore.GREEN
            + f"🎬 {row['Series_Title']}"
            + Fore.CYAN
            + f" | IMDb Rating: {row['IMDB_Rating']}"
        )
        count += 1

    if count == 5:
        break

if count == 0:
    print(Fore.RED + "\n❌ No matching movies found.")

print(Fore.YELLOW + "\nThank you for using the Movie Recommender!")