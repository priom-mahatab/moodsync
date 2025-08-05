import spotipy
from spotipy.oauth2 import SpotifyOAuth
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer
import json
import random
from transformers import pipeline
sentiment_pipeline = pipeline(
    "text-classification",
    model="j-hartmann/emotion-english-distilroberta-base"
)

nltk.download('vader_lexicon')
sia = SentimentIntensityAnalyzer()

client_id = "YOUR_CLIENT_ID"
client_secret = "YOUR_CLIENT_SECRET"
redirect_uri = "YOUR_REDIRECT_URL"
scope = "playlist-modify-public"
    
def music_genre_advanced(sentiment_result):
    label = sentiment_result['label']
    score = sentiment_result['score']
    compound = sentiment_result.get('compound', 0)  # Assuming compound score is available

    if label == "POSITIVE":
        if score > 0.9:
            return "Motivational, Upbeat, Energetic"
        elif score > 0.7:
            return "Positive, Happy, Chill"
        else:
            return "Light, Happy, Relaxing"
    elif label == "NEGATIVE":
        if score > 0.9:
            return "Sad, Calm, Melancholic, Mellow"
        elif score > 0.7:
            return "Relaxing, Chill, Stress Relief"
        else:
            return "Reflective, Lightly Calm"
    else:  # Neutral or mixed sentiments
        if compound > 0.5:
            return "Balanced, Easy Listening"
        elif compound < -0.5:
            return "Introspective, Thoughtful"
        else:
            return "Neutral, Background Music"

def get_advanced_sentiment_score(user_input):
    results = sentiment_pipeline(user_input)
    return results[0] # a dictionary with label and score

def get_user_feedback():
    feedback = input("Do you like the playlist? (Yes/No/Rate 1-5): ").strip().lower()
    return feedback

def load_user_history(user_id):
    try:
        with open('user_history.json', 'r') as f:
            user_data = json.load(f)
            if not user_data:
                return {"liked_genres": [], "disliked_genres": [], "playlist_history": []}
        return user_data.get(user_id, {"liked_genres": [], "disliked_genres": [], "playlist_history": []})
    except FileNotFoundError:
        return {"liked_genres": [], "disliked_genres": [], "playlist_history": []}
    
def save_user_history(user_id, user_data):
    try:
        with open('user_history.json', 'r') as f:
            all_user_data = json.load(f)
    except FileNotFoundError:
        all_user_data = {}
    
    all_user_data[user_id] = user_data
    with open('user_history.json', 'w') as f:
        json.dump(all_user_data, f, indent=4)


def create_playlist(sp, user_id, playlist_name, description=""):
    playlist = sp.user_playlist_create(user_id, playlist_name, public=True, description=description)
    print(f"Playlist: '{playlist_name}' created successfully!")
    return playlist

def add_tracks_to_playlist(sp, playlist_id, track_ids):
    sp.playlist_add_items(playlist_id, track_ids)
    print(f"Added {len(track_ids)} tracks to the playlist.")

def create_playlist_from_mood(sp, user_id, mood_input):
    sentiment_result = get_advanced_sentiment_score(mood_input)
    genre = music_genre_advanced(sentiment_result)

    results = sp.search(q=genre, type='track', limit=50)
    track_ids = [track['id'] for track in results['tracks']['items'] if track is not None]

    if track_ids:

        playlist_name = f"{mood_input} playlist"
        playlist_description = f"A playlist created based on your mood: {mood_input}"

        playlist = create_playlist(sp, user_id, playlist_name, playlist_description)
        add_tracks_to_playlist(sp, playlist['id'], track_ids)
        print(f"Playlist '{playlist_name}' created successfully!")

        return playlist_name, genre
    else:
        print("No valid tracks found to create a playlist.")
        return None, None

def main():
    sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id=client_id,
                                                            client_secret=client_secret,
                                                            redirect_uri=redirect_uri,
                                                            scope=scope))

    user_id = sp.current_user()['id']
    user_history = load_user_history(user_id)

    mood = input("How are you feeling today? ")
    playlist_name, genre = create_playlist_from_mood(sp, user_id, mood)


    if playlist_name and genre:
        feedback = get_user_feedback()

        if feedback == "yes":
            print("Great! Enjoy your playlist!")
            user_history["liked_genres"].append(genre)
            user_history['playlist_history'].append({"name": playlist_name, "liked": True})
        elif feedback == "no":
            print("Got it! We'll try to improve next time.")
            user_history["disliked_genres"].append(genre)
            user_history['playlist_history'].append({"name": playlist_name, "liked": False})
        elif feedback.isdigit() and int(feedback) >= 1 and int(feedback) <= 5:
            print("Thank you for the rating!")
            if int(feedback) >= 3:
                user_history["liked_genres"].append(genre)
            else:
                user_history["disliked_genres"].append(genre)
            user_history['playlist_history'].append({"name": playlist_name, "rating": feedback})
        save_user_history(user_id, user_history)
    else:
        print("No playlist was created.")

if __name__ == "__main__":
    main()

