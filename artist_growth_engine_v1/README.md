# Chichii Growth Engine V1

Ein lokales Starter-System für tägliches Musik-Marketing:
- Song-Kampagnen anlegen
- tägliche Video-Ideen generieren
- Hooks, Captions, Hashtags erzeugen
- Posting-Kalender als CSV exportieren
- Content-Produktion für TikTok, Instagram Reels und YouTube Shorts strukturieren

Wichtig:
Dieses System erzeugt keine Fake-Streams, keine Bot-Streams und umgeht keine Plattform-Regeln.
Ziel ist echter Content-Traffic zu Spotify, Apple Music, YouTube Music & Co.

## Start

```bash
cd chichii_growth_engine_v1
python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

Linux/Mac:
```bash
source .venv/bin/activate
```

Dann:
```bash
pip install -r requirements.txt
python app.py
```

Öffne danach:
http://127.0.0.1:8000

## Ablauf

1. Songdaten in `data/songs.json` anpassen.
2. `python app.py` starten.
3. Im Browser Tagesplan generieren.
4. CSV exportieren.
5. Videos in CapCut/Sora/Veo/Revid bauen.
6. Über TikTok Scheduler, Meta Business Suite oder YouTube Studio einplanen.

## Version 1 Features

- lokale Weboberfläche
- 30-Tage Kampagnenplanung
- Hook-Varianten
- Caption-Varianten
- Plattform-spezifische CTA-Texte
- Content Buckets
- Export als CSV
- einfacher Task-Workflow
