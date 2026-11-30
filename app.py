from flask import Flask, render_template, Response, jsonify, request
import cv2
import os
import time
import numpy as np
from deepface import DeepFace
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)

class EmotionSpotifyPlayer:
    def __init__(self):
        self.current_emotion = None
        self.camera = None
        self.setup_spotify()

    def setup_spotify(self):
        """Initialize Spotify API"""
        try:
            self.sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
                client_id=os.getenv('SPOTIPY_CLIENT_ID'),
                client_secret=os.getenv('SPOTIPY_CLIENT_SECRET')
            ))
            print("✅ Spotify connected successfully")
        except Exception as e:
            print(f"❌ Spotify connection failed: {e}")
            self.sp = None

    def start_camera(self):
        """Start webcam"""
        if self.camera is None:
            self.camera = cv2.VideoCapture(0)
        return self.camera.isOpened()

    def detect_emotion(self, frame):
        """Detect emotion using DeepFace"""
        try:
            result = DeepFace.analyze(frame, actions=['emotion'], enforce_detection=False, silent=True)
            if isinstance(result, list):
                return result[0]['dominant_emotion']
            return result.get('dominant_emotion')
        except Exception as e:
            print("Emotion detection error:", e)
            return None

    def get_spotify_recommendations(self, emotion, language='kannada'):
        """Get both playlists and songs based on emotion"""
        if not self.sp:
            print("⚠️ Spotify not initialized")
            return [], []

        # Map emotion to genres/playlists
        emotion_map = {
            'happy': 'party hits',
            'sad': 'chill acoustic',
            'angry': 'rock anthems',
            'fear': 'relax calm',
            'surprise': 'pop new releases',
            'neutral': 'focus instrumental'
        }

        query = f"{language} {emotion_map.get(emotion, 'mood songs')}"
        print(f"🎵 Searching Spotify for: {query}")

        # Fetch playlists
        playlists = []
        try:
            pl_results = self.sp.search(q=query, type='playlist', limit=6, market='IN')
            for item in pl_results['playlists']['items']:
                playlists.append({
                    'name': item['name'],
                    'image': item['images'][0]['url'] if item['images'] else '/static/default-music.png',
                    'spotify_url': item['external_urls']['spotify']
                })
        except Exception as e:
            print("Playlist search error:", e)

        # Fetch tracks
        tracks = []
        try:
            tr_results = self.sp.search(q=query, type='track', limit=10, market='IN')
            for item in tr_results['tracks']['items']:
                tracks.append({
                    'name': item['name'],
                    'artist': item['artists'][0]['name'],
                    'image': item['album']['images'][0]['url'] if item['album']['images'] else '/static/default-music.png',
                    'spotify_url': item['external_urls']['spotify']
                })
        except Exception as e:
            print("Track search error:", e)

        print(f"✅ Found {len(tracks)} songs and {len(playlists)} playlists for {emotion}")
        return tracks, playlists

    def generate_frames(self):
        """Stream webcam feed"""
        if not self.start_camera():
            while True:
                frame = np.zeros((480, 640, 3), dtype=np.uint8)
                cv2.putText(frame, "Camera Not Available", (50, 240),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
                ret, buffer = cv2.imencode('.jpg', frame)
                yield (b'--frame\r\nContent-Type: image/jpeg\r\n\r\n' + buffer.tobytes() + b'\r\n')
                time.sleep(0.1)

        frame_count = 0
        while True:
            success, frame = self.camera.read()
            if not success:
                break

            frame_count += 1
            if frame_count % 30 == 0:
                emotion = self.detect_emotion(frame)
                if emotion:
                    self.current_emotion = emotion
                    print(f"🧠 Detected Emotion: {emotion}")

            cv2.putText(frame, f"Emotion: {self.current_emotion or 'Detecting...'}",
                        (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            cv2.putText(frame, "Emotion-Based Spotify Recommender",
                        (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

            ret, buffer = cv2.imencode('.jpg', frame)
            yield (b'--frame\r\nContent-Type: image/jpeg\r\n\r\n' + buffer.tobytes() + b'\r\n')


# Initialize player
player = EmotionSpotifyPlayer()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/video_feed')
def video_feed():
    return Response(player.generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/get_emotion')
def get_emotion():
    return jsonify({'emotion': player.current_emotion})

@app.route('/get_music')
def get_music():
    emotion = request.args.get('emotion', 'happy')
    language = request.args.get('language', 'kannada')
    tracks, playlists = player.get_spotify_recommendations(emotion, language)
    return jsonify({
        'emotion': emotion,
        'language': language,
        'tracks': tracks,
        'playlists': playlists
    })

if __name__ == '__main__':
    print("🚀 Starting Emotion-Based Spotify Player...")
    print("📺 Open http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
