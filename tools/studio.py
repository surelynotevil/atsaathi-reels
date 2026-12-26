"""New-style ATSaathi Reels (content reset, 26 Dec 2026): voices, music, effects and props for motion/src2.

content/studio.json holds them, apart from reels.json, with their own fixed posting time and their own hash.
Line: {t: subtitle, say: spoken form (Devanagari for Hinglish), who: "ask" (second voice), do: [actions]}.
Standard library only, like voice.py (the laptop runs it with plain Python). Music and effects are made in code, so nothing to license.
"""
import array, base64, glob, hashlib, json, math, os, random, re, urllib.error, urllib.request, wave
import voice

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE = os.path.join(ROOT, "content", "studio.json")
SR = voice.SR
RATE = 1.12
LEAD, GAP, TAIL, STEP = 0.05, 0.14, 0.55, 160   # seconds, seconds, seconds, ms between a line's actions
VOICES = {("en", "me"): ["en-IN-Chirp3-HD-Iapetus"], ("en", "ask"): ["en-IN-Chirp3-HD-Kore", "en-IN-Chirp3-HD-Aoede"],
          ("hi", "me"): ["hi-IN-Chirp3-HD-Iapetus", "hi-IN-Chirp3-HD-Charon"], ("hi", "ask"): ["hi-IN-Chirp3-HD-Kore", "hi-IN-Chirp3-HD-Aoede"]}
SAY = [(r"\bLPA\b", "L P A"), (r"\bPF\b", "P F"), (r"\bJD\b", "J D"), (r"\bGST\b", "G S T"), (r"\bIT\b", "I T"), (r"₹\s?([\d,]+)", r"\1 rupees")]


def load():
    return json.load(open(FILE, encoding="utf-8")) if os.path.exists(FILE) else []


def code_hash():
    h = hashlib.sha1()
    for f in sorted(glob.glob(os.path.join(ROOT, "motion", "src2", "*"))) + [os.path.join(ROOT, "tools", "studio.py"), os.path.join(ROOT, "tools", "voice.py")]:
        h.update(open(f, "rb").read().replace(b"\r\n", b"\n"))
    return h.hexdigest()


def reel_hash(r):
    return "s" + hashlib.sha1((json.dumps(r, sort_keys=True) + code_hash()).encode()).hexdigest()[:11]


# ---------- voice ----------
def spoken(text):
    for pat, rep in SAY:
        text = re.sub(pat, rep, text)
    return voice.spoken(text)


def tts(text, lang, who):
    err = None
    for name in VOICES[(lang, who)]:
        body = {"input": {"text": spoken(text)}, "voice": {"languageCode": name[:5], "name": name},
                "audioConfig": {"audioEncoding": "LINEAR16", "sampleRateHertz": SR, "speakingRate": RATE}}
        req = urllib.request.Request(f"https://texttospeech.googleapis.com/v1/text:synthesize?key={voice.KEY}", data=json.dumps(body).encode(),
                                     headers={"Content-Type": "application/json"}, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                pcm = array.array("h"); pcm.frombytes(base64.b64decode(json.loads(r.read())["audioContent"])[44:])
            return voice._trim(pcm)
        except urllib.error.HTTPError as e:
            err = f"{e.code}: {e.read().decode(errors='replace')[:200]}"
            if e.code != 400:   # 400 = this voice is not offered; anything else is a real failure
                break
    raise SystemExit(f"Text-to-Speech failed {err}")


# ---------- sound, made in code ----------
def _tone(f, sec, decay, harm=(1.0, 0.35, 0.12)):
    out = []
    for i in range(int(sec * SR)):
        t = i / SR
        out.append(sum(a * math.sin(2 * math.pi * f * (k + 1) * t) for k, a in enumerate(harm)) * min(1, t / 0.005) * math.exp(-t / decay))
    return out


def _noise(sec, seed, env, smooth=1):
    rnd = random.Random(seed); y = 0.0; out = []
    n = int(sec * SR)
    for i in range(n):
        y += (rnd.gauss(0, 1) - y) / smooth; out.append(y * env(i / SR, i / n) * math.sqrt(smooth))
    return out


def _seq(parts, sec):
    out = [0.0] * int(sec * SR)
    for at, y in parts:
        s = int(at * SR)
        for i, v in enumerate(y):
            if s + i < len(out): out[s + i] += v
    return out


_FX = {}
def fx(kind):
    if kind not in _FX:
        _FX[kind] = {
            "ping": lambda: _seq([(0, _tone(1175, 0.3, 0.09)), (0.09, _tone(1568, 0.34, 0.12))], 0.45),
            "pop": lambda: [math.sin(2 * math.pi * (620 + 2200 * i / SR) * i / SR) * min(1, i / 70) * math.exp(-i / SR / 0.05) for i in range(int(0.16 * SR))],
            "stamp": lambda: [math.sin(2 * math.pi * (150 - 160 * i / SR) * i / SR) * math.exp(-i / SR / 0.07) * 1.2 for i in range(int(0.28 * SR))],
            "bad": lambda: [(1 if math.sin(2 * math.pi * (170 - 90 * i / SR) * i / SR) > 0 else -1) * math.exp(-i / SR / 0.16) * 0.34 for i in range(int(0.4 * SR))],
            "win": lambda: _seq([(0.075 * k, _tone(f, 0.5, 0.16)) for k, f in enumerate((784, 988, 1175, 1568))], 0.85),
            "scratch": lambda: _noise(0.34, 7, lambda t, p: (0.55 + 0.45 * math.sin(2 * math.pi * 17 * t)) * math.sin(math.pi * p) * 0.5, 2),
            "whoosh": lambda: _noise(0.35, 2, lambda t, p: math.sin(math.pi * p) ** 2 * 0.6, 14),
            "tick": lambda: _tone(1900, 0.05, 0.008),
            "key": lambda: _noise(0.05, 1, lambda t, p: math.exp(-t / 0.007) * 0.45),
            "scan": lambda: [0.35 * math.sin(2 * math.pi * (300 + 260 * i / SR) * i / SR) * math.sin(math.pi * i / (1.2 * SR)) for i in range(int(1.2 * SR))],
        }[kind]()
    return _FX[kind]


ACT_FX = {"in": ("ping", .3), "out": ("pop", .4), "better": ("win", .38), "note": ("pop", .4), "means": ("stamp", .55), "strike": ("scratch", .7), "circle": ("scratch", .7),
          "fix": ("pop", .5), "new": ("pop", .5), "glow": ("pop", .3), "scan": ("scan", .35), "robot": ("whoosh", .5), "found": ("win", .3), "win": ("win", .42), "why": ("pop", .4), "filter": ("whoosh", .6),
          "cut": ("scratch", .7), "total": ("win", .42), "day": ("whoosh", .45), "change": ("pop", .45), "card": ("whoosh", .55), "big": ("pop", .4), "meter": ("whoosh", .4)}
BEDS = {"tense": (112, [(110, 131, 165), (110, 131, 165), (98, 123, 147), (104, 131, 156)], .9, .3), "light": (104, [(131, 165, 196), (110, 131, 165), (87, 110, 131), (98, 123, 147)], .45, .9),
        "calm": (90, [(131, 165, 196), (98, 123, 147), (110, 131, 165), (87, 110, 131)], .3, .7)}


def bed(mood, n):
    bpm, bars, pulse, pluck = BEDS[mood]; beat = 60 / bpm; out = [0.0] * n; cache = {}

    def put(at, key, make, g):
        y = cache.get(key) or cache.setdefault(key, make()); s = int(at * SR)
        for i in range(min(len(y), n - s)):
            out[s + i] += y[i] * g
    k = 0
    while k * beat * SR < n:
        ch = bars[(k // 4) % 4]
        put(k * beat, ("b", ch[0]), lambda: _tone(ch[0] / 2, beat * .9, .16, (1, .5, .2)), pulse)
        for j in range(2):
            f = ch[(k + j) % 3] * 4
            if (k + j * .5) * beat * SR < n:
                put((k + j * .5) * beat, ("p", f), lambda: _tone(f, .4, .11, (1, .2)), .14 * pluck)
        k += 1
    m = max(map(abs, out)) or 1
    return [v / m for v in out]


def soundtrack(lines, acts, total_ms, mood, path):
    """lines: [(start ms, pcm)]. Voice first, bed dipped under it, effects on the actions; RMS-matched to about -14 LUFS with a soft limiter."""
    n = int(total_ms / 1000 * SR); v = [0.0] * n; talk = bytearray(n // 240 + 2)
    pk = max((max(map(abs, y)) for _, y in lines if len(y)), default=1) or 1
    for t0, y in lines:
        s = int(t0 / 1000 * SR)
        for i in range(min(len(y), n - s)):
            v[s + i] = y[i] / pk * .82
        for b in range(max(0, s // 240 - 12), min(len(talk), (s + len(y)) // 240 + 12)):
            talk[b] = 1
    music = bed(mood, n); g = .17
    for i in range(n):
        g += ((.075 if talk[i // 240] else .17) - g) * .0006
        v[i] += music[i] * g
    for a in acts:
        name, gain = ACT_FX.get(a["k"], (None, 0))
        if a["k"] in ("stamp", "verdict"): name, gain = ("stamp", .6) if a.get("good", a.get("ok", True)) else ("bad", .5)
        evs = [(a["at"] + 750 * j, "tick", .8) for j in range(a["n"])] if a["k"] == "timer" else [(a["at"], name, gain)] if name and a["at"] > 0 else []
        for at, nm, gn in evs:
            s = int(at / 1000 * SR)
            for i, y in enumerate(fx(nm)):
                if s + i < n: v[s + i] += y * gn * .55
    # loud part of the track (blocks near speech level), then gain and a soft knee
    blocks = [sum(x * x for x in v[i:i + 9600]) / 9600 for i in range(0, max(1, n - 9600), 4800)] or [1e-6]
    top = [b for b in blocks if b > max(blocks) * .05]; gain = 10 ** (-12.1 / 20) / math.sqrt(sum(top) / len(top))
    out = array.array("h", (int(32767 * .9 * math.tanh(x * gain * 1.05)) for x in v))
    for i in range(min(n, 2400)):   # last 0.1 s
        out[-1 - i] = int(out[-1 - i] * i / 2400)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes())


def props_for(r):
    lang = r.get("lang", "en"); t = LEAD; pcm, times, acts = [], [], []
    for ln in r["lines"]:
        say = ln.get("say") or ln.get("t") or ""
        y = tts(say, "hi" if re.search(r"[\u0900-\u097F]", say) else "en", ln.get("who", "me")) if say and voice.KEY else array.array("h", [0] * int(SR * (max(.7, len((ln.get("t") or "").split()) / 3.0) if say else 0)))
        start = t; end = start + len(y) / SR; pcm.append((round(start * 1000), y)); times.append((round(start * 1000), round(end * 1000)))
        for j, a in enumerate(ln.get("do", [])):
            at = 0 if not acts and not pcm[:-1] and a["k"] in ("in", "day", "card") else round(start * 1000) + a.get("after", STEP * j)
            acts.append(dict(a, at=at))
        t = max(end + GAP, start + ln.get("hold", 0))
    total = round((t + TAIL) * 1000)
    rel = f"audio/{r['id']}.wav"; soundtrack(pcm, acts, total, r.get("mood", "tense"), os.path.join(ROOT, "motion", "public", rel))
    subs = [(ln["t"], tm) for ln, tm in zip(r["lines"], times) if ln.get("t")]
    pages = [{k: p[k] for k in ("words", "startMs", "endMs")} for p in voice.pages([s[0] for s in subs], [s[1] for s in subs], max_words=4)]
    return {"id": r["id"], "design": r["design"], "tag": r["tag"], "durationMs": total, "audio": rel, "acts": acts, "pages": pages, "data": r.get("data", {})}
