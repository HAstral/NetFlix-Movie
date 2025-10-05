# Importing pandas and matplotlib
import pandas as pd
import matplotlib.pyplot as plt

# Read in the Netflix CSV as a DataFrame
netflix_df = pd.read_csv("netflix_data.csv")
# Start coding here! Use as many cells as you like
netflix_subset = netflix_df[netflix_df["type"]=="Movie"]
subset=netflix_subset[(netflix_subset["release_year"]>=1990)]
movie_1990s = subset[(subset["release_year"]<2000)]
plt.hist(movie_1990s["duration"])
plt.title("The most frequent movie duration in th 1990s")
plt.xlabel("Duration (minutes)")
plt.ylabel("Number of Movies")
plt.show()
duration = 100
action_movie = movie_1990s[(movie_1990s["genre"]=="Action")]
short_movie_count=0
for label,row in action_movie.iterrows():
    if row["duration"]<90:
        short_movie_count +=1
    else:
        short_movie_count=short_movie_count

print(short_movie_count)