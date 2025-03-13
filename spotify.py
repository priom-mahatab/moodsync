import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer
import json
import random
from transformers import pipeline
sentiment_pipeline = pipeline("sentiment-analysis")

nltk.download('vader_lexicon')
sia = SentimentIntensityAnalyzer()

client_id = "36117d449ce641fab05218c0523614bd"
client_secret = "3bccaf37ffb546e0b2dcaef71bb95da7"
    
def music_genre_advanced(sentiment_result):
    label = sentiment_result['label']
    score = sentiment_result['score']

    if label == "POSITIVE" and score > 0.9:
        return "Motivational, Upbeat, Energetic"
    elif label == "POSITIVE" and score > 0.7:
        return "Positive, Happy, Chill"
    elif label == "POSITIVE":
        return "Light, Happy, Relaxing"
    elif label == "NEGATIVE" and score > 0.9:
        return "Sad, Calm, Melancholic, Mellow"
    elif label == "NEGATIVE" and score > 0.7:
        return "Relaxing, Chill, Stress Relief"
    else:
        return "Reflective, Lightly Calm"

def get_advanced_sentiment_score(user_input):
    results = sentiment_pipeline(user_input)
    return results[0] # a dictionary with label and score

def get_user_feedback():
    feedback = input("Do you like the playlist? (Yes/No/Rate 1-5):").strip().lower()
    return feedback

def load_user_history(user_id):
    try:
        with open('user_history.json', 'r') as f:
            user_data = json.load(f)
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

def main():

    user_id = input("Enter your user ID: ")
    user_history = load_user_history(user_id)

    if user_history["liked_genres"]:
        genre += ", " + ", ".join(user_history["liked_genres"])

    mood = input("How are you feeling today? ")
    adv_sentiment_score = get_advanced_sentiment_score(mood)
    genre = music_genre_advanced(adv_sentiment_score)


    sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(client_id=client_id,
                                                            client_secret=client_secret))

    results = sp.search(q=genre, type="playlist", limit=10)


    valid_playlists = [p for p in results['playlists']['items'] if p is not None]
    if valid_playlists:
        for idx, playlist in enumerate(valid_playlists):
            if playlist and 'name' in playlist and 'external_urls' in playlist and 'spotify' in playlist['external_urls']:
                print(f"{idx + 1}: {playlist['name']} - {playlist['external_urls']['spotify']}")

                feedback = get_user_feedback()

                if feedback == "yes":
                    print("Great! Enjoy your playlist!")
                    user_history["liked_genres"].append(genre)
                    user_history['playlist_history'].append({"name": playlist['name'], "liked": True})

                elif feedback == "no":
                    print("Got it! We'll try to improve next time.")
                    user_history["disliked_genres"].append(genre)
                    user_history['playlist_history'].append({"name": playlist['name'], "liked": False})
                
                else:
                    print("Thank you for the rating!")
                    if int(feedback) >= 3 and int(feedback) <= 5:
                        user_history['liked_genres'].append(genre)
                    elif int(feedback) >= 1 and int(feedback) <= 2:
                        user_history['disliked_genres'].append(genre)

                    user_history['playlist_history'].append({"name": playlist['name'], "rating": feedback})
                
                save_user_history(user_id, user_history)

            else:
                print(f"{idx + 1}: Missing required information")
    else:
        print("No valid playlists found")

if __name__ == "__main__":
    main()

