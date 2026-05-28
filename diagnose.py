import requests
import base64

CLIENT_ID = "2faf2f691ea840f79fcfa7c19e81033c"
CLIENT_SECRET = "120b9bb08bbb429192031d19b668c464"
REFRESH_TOKEN = "AQBwdFbFFn6qDADJEn9Q3Lri0xu3nOljFtCcnrrTrxt0NdRLBL6OoalQnALP1dam6KuHMdFDeBqwikTuUykPcgdNtUiXdoee_qH3XZy3qAp8PGeyZ0mJFTW25CORWVEi7CU"

print("\n--- 🔍 NEW SPOTIFY DIAGNOSTICS ---")

# 1. Trade refresh token for a live access token
auth_str = f"{CLIENT_ID}:{CLIENT_SECRET}"
b64_auth_str = base64.b64encode(auth_str.encode()).decode()

res = requests.post(
    "https://accounts.spotify.com/api/token",
    data={"grant_type": "refresh_token", "refresh_token": REFRESH_TOKEN},
    headers={"Authorization": f"Basic {b64_auth_str}"}
).json()

if "access_token" not in res:
    print("❌ FAILED TO LOGIN. Check your credentials.")
    print(res)
    exit()

access_token = res['access_token']
headers = {"Authorization": f"Bearer {access_token}", "Content-Type": "application/json"}
print(f"✅ Token valid! Granted Scopes: {res.get('scope', 'NONE')}")

# 2. Check the logged-in user profile
user_res = requests.get(
    "https://api.spotify.com/v1/me",
    headers=headers
).json()
print(f"✅ Logged in as: {user_res.get('display_name')} (ID: {user_res.get('id')})")

# 3. Attempt to create a public test playlist using the NEW endpoint
print("\nAttempting to create a test playlist using POST /v1/me/playlists...")
create_res = requests.post(
    "https://api.spotify.com/v1/me/playlists",
    headers=headers,
    json={"name": "New Endpoint Test", "public": True}
)

if create_res.status_code in [200, 201]:
    print("🎉 SUCCESS! The new endpoint works perfectly. Playlist created.")
else:
    print(f"❌ FAILED. Spotify rejected the request.")
    print(f"Error Code: {create_res.status_code}")
    print(f"Raw Spotify Error: {create_res.json()}")
print("---------------------------------\n")