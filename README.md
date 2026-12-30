# ATSaathi Reels

Scripts and renderer for the Instagram Reels of [ATSaathi](https://atsaathi.com), the free ATS resume checker for Indian job seekers.

- `content/make_week1.py` → `content/reels.json`: one Reel per slot (08:47 myth vs fact, 13:17 six-second test, 18:47 live scan, 21:37 before and after).
- `content/make_studio.py` → `content/studio.json`: written new-style Reels, each with its own time.
- `tools/auto.py` + `tools/auto_bank.py`: fills every day from 15 Jan 2027 that has fewer than 5 written Reels, so scripts never run out. Check with `python tools/test_auto.py`.
- `tools/voice.py`: Google Text-to-Speech voice-over (en-IN Chirp 3 HD, Iapetus), timed per sentence.
- `motion/`: Remotion animation (1080×1920, 30 fps).
- `.github/workflows/render.yml`: renders the next 10 days daily and hosts the MP4s on the `media` branch with `manifest.json`.

Posting happens elsewhere; this repo only makes the videos.
