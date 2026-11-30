# Emotion-Based Spotify Recommender

This Flask web application uses your webcam to detect facial emotions in real time and recommends songs and playlists from Spotify that match your current mood. The app features a web interface with live video streaming and supports multiple languages for music recommendations.

## Features

- Real-time emotion detection using DeepFace and webcam
- Live video streaming in the web interface
- Spotify song and playlist recommendations based on detected emotion
- Multi-language support for music recommendations (default: Kannada)
- Web-based interface with responsive design
- Direct links to play music on Spotify

## Setup

### Prerequisites

- Python 3.7+
- Webcam
- Spotify Developer Account

### Installation

1. Clone or download this repository.
Turn On Virtual Env.......
  python -m venv venv
  venv\Scripts\activate


2. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

   If you encounter issues with DeepFace or spotipy, install them separately:
   ```
   pip install deepface
   pip install spotipy
   ```

### Spotify Developer Setup

1. Go to [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
2. Create a new app
3. Add `http://localhost:8888/callback` as the Redirect URI in your app settings
4. Copy the Client ID and Client Secret

### API Keys Setup

Create a `.env` file in the project root with your API keys:
```
SPOTIPY_CLIENT_ID=your_spotify_client_id
SPOTIPY_CLIENT_SECRET=your_spotify_client_secret
SPOTIPY_REDIRECT_URI=http://localhost:8888/callback
```

### Running the Application

Run the Flask application:
```
python app.py
```

The application will start on `http://localhost:5000`. Open this URL in your web browser to access the emotion-based music recommender.

The app will:
1. Load environment variables and initialize Spotify API
2. Start the webcam for real-time emotion detection
3. Display a live video feed with emotion overlay
4. Allow you to get music recommendations based on your current emotion
5. Show recommended songs and playlists in the web interface

Click "Get Recommendations" to fetch music based on your detected emotion.

## Usage

1. Open `http://localhost:5000` in your web browser
2. Allow camera access when prompted
3. Watch the live video feed - your detected emotion will appear on screen
4. Click "Get Recommendations" to fetch music based on your current emotion
5. Browse recommended songs and playlists in the right panel
6. Click on any song or playlist to open it directly in Spotify

The app supports multiple emotions: happy, sad, angry, fear, surprise, and neutral. Music recommendations are tailored to match your detected mood and are searched in Kannada by default.

### Language Support

The app currently searches for music in Kannada language. The language can be modified in the code by changing the `language` parameter in the `get_spotify_recommendations` method call.

## Dependencies

- Flask: Web framework for the application
- opencv-python: For webcam access and video processing
- deepface: For emotion detection from facial expressions
- spotipy: For Spotify API integration
- python-dotenv: For loading environment variables
- numpy: For numerical operations
- tensorflow: Machine learning framework (required by deepface)
- tf-keras: Keras integration for TensorFlow

## Troubleshooting

- If webcam doesn't open, ensure your camera is not in use by another application
- If API errors occur, verify your API keys in the `.env` file
- For DeepFace issues, ensure you have the required models downloaded (it will download automatically on first use)