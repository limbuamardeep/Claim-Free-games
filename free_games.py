import json
import re
import tkinter as tk
import webbrowser
from datetime import datetime, timezone
from html import unescape
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

URL = (
    "https://store-site-backend-static.ak.epicgames.com/freeGamesPromotions?country=NP"
)
STEAM_URL = (
    "https://store.steampowered.com/search/results/"
    "?specials=1&maxprice=free&category1=998&infinite=1&cc=NP&l=english"
)

window = tk.Tk()
window.title("Claim Free games")
window.geometry("520x360")


def steam_games():
    with urlopen(STEAM_URL, timeout=20) as response:
        html = json.load(response)["results_html"]

    pattern = r'data-ds-appid="(\d+)".*?<span class="title">(.*?)</span>'

    results = []
    for appid, title in re.findall(pattern, html, re.S):
        url = f"https://store.steampowered.com/app/{appid}/"
        results.append((unescape(title), url))

    return results


def epic_games():
    with urlopen(URL, timeout=20) as response:
        data = json.load(response)

    games = data["data"]["Catalog"]["searchStore"]["elements"]

    results = []
    for game in games:
        if is_free_now(game):
            results.append((game["title"], claim_url(game)))

    return results


def is_free_now(game):
    if game["price"]["totalPrice"]["discountPrice"] != 0:
        return False
    promotions = game.get("promotions") or {}
    now = datetime.now(timezone.utc)
    for group in promotions.get("promotionalOffers", []):
        for offer in group["promotionalOffers"]:
            start = datetime.fromisoformat(offer["startDate"].replace("Z", "+00:00"))
            end = datetime.fromisoformat(offer["endDate"].replace("Z", "+00:00"))
            if start <= now < end:
                return True

    return False


def claim_url(game):
    return (
        "https://store.epicgames.com/purchase"
        f"?offers=1-{game['namespace']}-{game['id']}"
    )


try:
    free_games = epic_games() + steam_games()
except (HTTPError, URLError, json.JSONDecodeError, KeyError):
    free_games = []

if not free_games:
    tk.Label(window, text="No free games available right now").pack(pady=20)
for title, url in free_games:
    row = tk.Frame(window)
    row.pack(fill="x", padx=12, pady=4)
    tk.Label(row, text=title).pack(side="left")
    tk.Button(
        row, text="Add to library", command=lambda u=url: webbrowser.open(u)
    ).pack(side="right")

window.mainloop()
