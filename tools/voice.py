"""Voice-over for ATSaathi Reels: Google Cloud Text-to-Speech (Chirp 3 HD, en-IN), one call per sentence.

synth(texts, out_wav) -> list of (start_ms, end_ms) per sentence, total_ms
Each sentence is synthesised on its own so we know exactly when it starts; words inside a sentence are
timed by their share of the characters. Standard library only (wave + array), no ffmpeg needed.
Env: GOOGLE_TTS_KEY, TTS_VOICE (default en-IN-Chirp3-HD-Iapetus), TTS_RATE (default 1.05).
Without a key it writes silence and estimates timings (local previews).
"""
import array, base64, json, os, re, urllib.error, urllib.request, wave

KEY = os.environ.get("GOOGLE_TTS_KEY", "").strip()
VOICE = os.environ.get("TTS_VOICE", "en-IN-Chirp3-HD-Iapetus")
RATE = float(os.environ.get("TTS_RATE", "1.05"))
SR = 24000
LEAD, GAP, HOOK_GAP, TAIL = 0.12, 0.30, 0.18, 1.6   # seconds

# how words are said (screen keeps the written form)
SAY = [
    (r"\batsaathi\.com\b", "A T S Saathi dot com"), (r"\bATSaathi\b", "A T S Saathi"), (r"\bATS\b", "A T S"),
    (r"\bPower BI\b", "Power B I"), (r"\bCTC\b", "C T C"), (r"\bHR\b", "H R"), (r"\bQA\b", "Q A"), (r"\bUI/UX\b", "U I, U X"),
    (r"\bSQL\b", "S Q L"), (r"\bMBA\b", "M B A"), (r"\bBPO\b", "B P O"), (r"\bCV\b", "C V"), (r"\bKPIs?\b", lambda m: "K P I" + ("s" if m.group(0).endswith("s") else "")),
    (r"\bPDFs?\b", lambda m: "P D F" + ("s" if m.group(0).endswith("s") else "")), (r"\bAWS\b", "A W S"), (r"\bCRM\b", "C R M"),
    (r"\bSEO\b", "S E O"), (r"\bJD\b", "J D"), (r"(\d+)%", r"\1 percent"), (r"\be\.g\.", "for example"), (r" → ", " to "), (r"\|", " "),
]


def spoken(text):
    for pat, rep in SAY:
        text = re.sub(pat, rep, text)
    return text


def _tts(text):
    body = {"input": {"text": text}, "voice": {"languageCode": "en-IN", "name": VOICE},
            "audioConfig": {"audioEncoding": "LINEAR16", "sampleRateHertz": SR, "speakingRate": RATE}}
    req = urllib.request.Request(f"https://texttospeech.googleapis.com/v1/text:synthesize?key={KEY}",
                                 data=json.dumps(body).encode(), headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            raw = base64.b64decode(json.loads(r.read())["audioContent"])
    except urllib.error.HTTPError as e:
        raise SystemExit(f"Text-to-Speech failed {e.code}: {e.read().decode(errors='replace')[:300]}")
    pcm = array.array("h"); pcm.frombytes(raw[44:])   # LINEAR16 comes with a 44-byte WAV header
    return pcm


def _trim(pcm, thr=500):
    """Cut the silence the voice adds before and after each sentence."""
    i, j = 0, len(pcm)
    while i < j and abs(pcm[i]) < thr: i += 1
    while j > i and abs(pcm[j - 1]) < thr: j -= 1
    pad = int(0.03 * SR)
    return pcm[max(0, i - pad):min(len(pcm), j + pad)]


def synth(texts, out_wav):
    out = array.array("h", [0] * int(LEAD * SR))
    times = []
    for k, t in enumerate(texts):
        if KEY:
            pcm = _trim(_tts(spoken(t)))
        else:  # preview: ~2.7 words a second
            pcm = array.array("h", [0] * int(SR * max(1.0, len(t.split()) / 2.7)))
        start = len(out) / SR
        out.extend(pcm)
        times.append((round(start * 1000), round(len(out) / SR * 1000)))
        out.extend([0] * int((HOOK_GAP if k == 0 else GAP) * SR))
    out.extend([0] * int(TAIL * SR))
    with wave.open(out_wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes())
    return times, round(len(out) / SR * 1000)


def pages(texts, times, max_words=5):
    """On-screen subtitle pages: 2-5 words, broken at punctuation, each word timed by its character share."""
    res = []
    for li, (t, (a, b)) in enumerate(zip(texts, times)):
        words = t.replace("|", " ").split()
        n = sum(len(w) + 1 for w in words) or 1
        acc, timed = 0, []
        for w in words:
            s = a + (b - a) * acc / n; acc += len(w) + 1
            timed.append({"w": w, "startMs": round(s), "endMs": round(a + (b - a) * acc / n)})
        for tw in timed:
            tw["line"] = li
        line_pages, cur = [], []
        for tw in timed:
            cur.append(tw)
            if len(cur) >= max_words or (re.search(r"[,.:;?!]$", tw["w"]) and len(cur) >= 2):
                line_pages.append(cur); cur = []
        if cur:
            if line_pages and len(cur) == 1 and len(line_pages[-1]) <= max_words:
                line_pages[-1].append(cur[0])   # never leave one word on its own
            else:
                line_pages.append(cur)
        res.extend(line_pages)
    out = []
    for pg in res:
        out.append({"text": " ".join(w["w"] for w in pg), "startMs": pg[0]["startMs"], "endMs": pg[-1]["endMs"], "line": pg[0]["line"],
                    "words": [{"w": w["w"], "startMs": w["startMs"], "endMs": w["endMs"]} for w in pg]})
    return out
