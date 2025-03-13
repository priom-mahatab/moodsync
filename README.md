# AI-Powered Music Recommendation System

An AI-driven music recommendation system that suggests Spotify playlists based on user sentiment analysis. It leverages NLP models to understand user emotions and refines recommendations based on user feedback.

---

## Features

- Sentiment Analysis:

  - Uses Hugging Face's Transformer model and NLTK Vader to analyze user mood.

- Spotify Playlist Fetching:

  - Integrates with the Spotify Web API to fetch playlists matching the user's mood.

- Adaptive Learning:

  - Learns from user feedback to improve future recommendations.

- User History:

  - Stores user preferences and feedback in a JSON-based history system.

---

## How It Works

1. The user inputs their mood in natural language.
2. The system analyzes the sentiment score (positive, neutral, or negative).
3. Based on sentiment, a music genre is selected.
4. The Spotify API fetches relevant playlists matching the mood.
5. The user rates the recommendation (Yes/No or 1-5).
6. Feedback is stored to improve future recommendations.

---

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/music-recommender.git
cd music-recommender
```

### 2. Create & Activate a Virtual Environment

Mac/Linux:

```bash
python -m venv venv
source venv/bin/activate
```

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Spotify API Credentials

- Go to the [Spotify Developer Dashboard](https://developer.spotify.com/dashboard/).
- Create an app and get the client\_id and client\_secret.
- Replace the placeholders in main.py:

```python
client_id = "your_client_id_here"
client_secret = "your_client_secret_here"
```

---

## Usage

Run the program and enter how you feel:

```bash
python spotify.py
```

Example:

```plaintext
How are you feeling today?
▶ "I'm feeling super happy and excited!"
```

The system will fetch Spotify playlists based on your mood.

---

## User History & Learning

- The system remembers liked and disliked genres in user\_history.json.
- Future recommendations adapt to user preferences.

### Planned Improvements:

- Improve sentiment-to-music mappings.
- Add personalized track recommendations (not just playlists).
- Implement real-time feedback learning.

---

## License

This project is open-source and available under the MIT License.

