import spotipy
from spotipy.oauth2 import SpotifyOAuth
import json

CLIENT_ID = "2faf2f691ea840f79fcfa7c19e81033c"
CLIENT_SECRET = "120b9bb08bbb429192031d19b668c464"

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET,
    redirect_uri="http://127.0.0.1:8080",
    scope="playlist-modify-public",
    show_dialog=True
))

sp.current_user()

with open(".cache", "r") as f:
    token_info = json.load(f)
    print("\n--- COPY THIS REFRESH TOKEN ---")
    print(token_info["refresh_token"])
    print("-------------------------------\n")