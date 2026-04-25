import csv
import json
import random
from datetime import date, timedelta
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"
SONGS_FILE = DATA_DIR / "songs.json"
EXPORT_DIR = Path(__file__).parent / "exports"
EXPORT_DIR.mkdir(exist_ok=True)

POST_TIMES = ["06:30", "12:15", "18:30", "21:15"]

PLATFORMS = ["TikTok", "Instagram Reels", "YouTube Shorts"]

CONTENT_BUCKETS = [
    "Anime cinematic scene",
    "POV heartbreak scene",
    "Lyrics on screen",
    "Mystery artist teaser",
    "Behind the mask / Who is Chichii",
    "Night drive mood",
    "Fan challenge / use this sound",
    "Comment bait emotional question",
    "Spotify full-song CTA",
    "Story episode continuation"
]

HOOKS = [
    "Du hast sie verloren, aber dich selbst gefunden.",
    "Dieser Song klingt wie eine Nachricht, die nie abgeschickt wurde.",
    "Wenn du nachts zu viel nachdenkst, ist das dein Sound.",
    "Sie dachte, du brichst. Du wurdest gefährlich ruhig.",
    "Ein letztes Mal hören… und dann weitergehen.",
    "Das ist kein Song. Das ist ein Gefühl, das zurückkommt.",
    "Wenn Schmerz ein Anime-Finale hätte, würde es so klingen.",
    "Nur echte Herzen verstehen diese Stelle.",
    "Speicher dir das, bevor es jeder kennt.",
    "Der Drop ist für alle, die nie eine Entschuldigung bekommen haben."
]

CAPTION_TEMPLATES = [
    "{hook}\n\n🎧 Full Song: Link in Bio\n#Chichii #NewMusic #Spotify #TikTokMusic #Reels",
    "{hook}\n\nWenn du das fühlst: speichern & an jemanden schicken, der es verstehen würde.\n#Chichii #SadMusic #AnimeVibes #Spotify",
    "{hook}\n\nWelche Zeile trifft härter? Schreib sie in die Kommentare.\n#WhoIsChichii #NewArtist #MusicTok",
    "{hook}\n\nBenutz den Sound für deinen Moment.\n#ChichiiSound #UseThisSound #Spotify",
]

VIDEO_PROMPTS = [
    "cinematic anime girl silhouette on rooftop at night, neon city, emotional wind, dramatic camera push, lyrics overlay space",
    "dark luxury night drive through rainy city, reflections, slow motion, mysterious female artist aura, no face reveal",
    "masked female performer under purple and blue lights, smoke, cinematic lens, powerful confident body language",
    "lonely train station at midnight, phone screen glowing, message unsent, emotional visual storytelling",
    "comic panel style heartbreak sequence, glitch transitions, close-up hands, no clear face, cinematic shadows",
]

def load_config():
    with SONGS_FILE.open("r", encoding="utf-8") as f:
        return json.load(f)

def generate_plan(days=7, posts_per_day=4, song_title=None):
    cfg = load_config()
    songs = cfg["songs"]
    if song_title:
        songs = [s for s in songs if s["title"].lower() == song_title.lower()] or songs

    rows = []
    start = date.today()

    for d in range(days):
        current_date = start + timedelta(days=d)
        for i in range(posts_per_day):
            song = random.choice(songs)
            platform = PLATFORMS[i % len(PLATFORMS)]
            hook = random.choice(HOOKS)
            caption = random.choice(CAPTION_TEMPLATES).format(hook=hook)
            bucket = random.choice(CONTENT_BUCKETS)
            prompt = random.choice(VIDEO_PROMPTS)

            rows.append({
                "date": current_date.isoformat(),
                "time": POST_TIMES[i % len(POST_TIMES)],
                "platform": platform,
                "artist": cfg["artist"],
                "song": song["title"],
                "snippet": song.get("best_snippet_seconds", ""),
                "content_bucket": bucket,
                "hook": hook,
                "caption": caption,
                "video_prompt": prompt,
                "cta": "Full Song über Link in Bio / Spotify Profil",
                "status": "TO_CREATE"
            })
    return rows

def export_csv(rows, filename="chichii_posting_plan.csv"):
    path = EXPORT_DIR / filename
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    return path
