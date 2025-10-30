from livekit import api
import os
from dotenv import load_dotenv

load_dotenv()

# Create access token (only pass key + secret)
token = api.AccessToken(
    api_key=os.getenv("LIVEKIT_API_KEY"),
    api_secret=os.getenv("LIVEKIT_API_SECRET"),
)

# Set required fields
token.identity = "browser-user"   # 🔹 unique participant identity
token.name = "William"            # optional display name

# Grant permission to join a room
grant = api.VideoGrants(room_join=True, room="voicebot-room")
token.with_grants(grant)

# Output the JWT
print(token.to_jwt())
