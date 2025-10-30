from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from livekit import api
import os
from dotenv import load_dotenv

load_dotenv()

LIVEKIT_API_KEY = os.getenv("LIVEKIT_API_KEY", "devkey")
LIVEKIT_API_SECRET = os.getenv("LIVEKIT_API_SECRET", "secret")

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/token")
def get_token(identity: str = Query(..., description="User identity")):
    """Generate a LiveKit access token for the given user"""


    # token = api.AccessToken(os.getenv('LIVEKIT_API_KEY'), os.getenv('LIVEKIT_API_SECRET')) \
    #     .with_identity("identity") \
    #     .with_name("name") \
    #     .with_grants(api.VideoGrants(
    #         room_join=True,
    #         room="my-room",
    #     )).to_jwt()
    # print(token)
    # return {"token": token}


    room_name = "voicebot-room"
    grant = api.VideoGrants(room_join=True, room=room_name)

    token = api.AccessToken(LIVEKIT_API_KEY, LIVEKIT_API_SECRET)
    token.identity = identity
    token.with_grants(grant)

    return {"token": token.to_jwt()}
