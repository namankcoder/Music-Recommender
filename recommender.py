import pandas as pd

# Load songs data
songs_df = pd.read_csv("songs.csv")

def recommend(song_title):
    # Check if song exists
    song = songs_df[songs_df['song_name'].str.lower() == song_title.lower()]
    if song.empty:
        return ["Song not found, try another!"]

    genre = song.iloc[0]['genre']
    
    # Recommend other songs from same genre except the input song
    recs = songs_df[(songs_df['genre'] == genre) & (songs_df['song_name'].str.lower() != song_title.lower())]
    
    return recs['song_name'].head(3).tolist()
