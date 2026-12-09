import requests
from lmt.config import RIOT_API_KEY, PLATFORM_HOST, QUEUE_NAME

url =f"{PLATFORM_HOST}/lol/league/v4/challengerleagues/by-queue/{QUEUE_NAME}"
r = requests.get(url, headers={"X-Riot-Token": RIOT_API_KEY}, timeout=10)
r.raise_for_status()
entries = r.json()["entries"]
print(len(entries), "Challenger players")
for e in sorted(entries, key=lambda e: e["leaguePoints"], reverse=True)[:5]:
    print(e["leaguePoints"], "LP")
print(entries[0].keys())
