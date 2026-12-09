import os
from dotenv import load_dotenv

load_dotenv()

RIOT_API_KEY = os.getenv("RIOT_API_KEY", "")
PLATFORM_HOST = "https://na1.api.riotgames.com" # ladder, summoner
REGIONAL_HOST = "https://americas.api.riotgames.com" # account, match
QUEUE_NAME = "RANKED_SOLO_5x5"
QUEUE_ID = 420
MIN_GAP_SECONDS = 1.25
