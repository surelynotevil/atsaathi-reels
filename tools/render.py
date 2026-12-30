"""Render ATSaathi Reels from content/reels.json.

python tools/render.py --from 2026-12-20 --days 7          # every Reel dated in that window
python tools/render.py --ids 2026-12-20-0847 --preview     # silent preview, first 12 s only
Output: out/<id>.mp4, out/<id>.jpg (cover) and out/rendered.json (what was made, for the manifest).
Env: GOOGLE_TTS_KEY (voice; without it the audio is silent), CHROME_PATH (local Chrome), SKIP (comma ids already hosted).
"""
import argparse, datetime, glob, hashlib, json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import voice
import studio
import auto

CTA = "Check your resume for free at atsaathi.com. Link in bio."


def load():
    return json.load(open(os.path.join(ROOT, "content", "reels.json"), encoding="utf-8"))


def code_hash():
    h = hashlib.sha1(voice.VOICE.encode() + str(voice.RATE).encode())
    for f in sorted(glob.glob(os.path.join(ROOT, "motion", "src", "*")) + [os.path.join(ROOT, "tools", "voice.py")]):
        h.update(open(f, "rb").read())
    return h.hexdigest()


def reel_hash(r, code):
    return hashlib.sha1((json.dumps(r, sort_keys=True) + code).encode()).hexdigest()[:12]


def props_for(r):
    lines = list(r["lines"])
    if not lines or lines[-1].get("beat") != "cta":
        lines.append({"t": CTA, "beat": "cta"})
    texts = [l["t"] for l in lines]
    wav_rel = f"audio/{r['id']}.wav"
    times, total = voice.synth(texts, os.path.join(ROOT, "motion", "public", wav_rel))
    return {
        "id": r["id"], "design": r["design"], "durationMs": total, "audio": wav_rel, "hook": r["hook"],
        "lines": [{"text": l["t"], "beat": l.get("beat"), "startMs": a, "endMs": b} for l, (a, b) in zip(lines, times)],
        "pages": voice.pages(texts, times), "data": r.get("data", {}),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--from", dest="start", default=datetime.date.today().isoformat())
    ap.add_argument("--days", type=int, default=7)
    ap.add_argument("--ids", default="")
    ap.add_argument("--preview", action="store_true")
    a = ap.parse_args()
    reels = load() + studio.load()   # studio = the new style (content/studio.json), rendered from motion/src2
    if a.ids:
        want = set(a.ids.split(","))
        reels += auto.by_ids(want)   # automatic Reels (from 15 Jan 2027): written on the spot from tools/auto_bank.py
        todo = [r for r in reels if r["id"] in want]
    else:
        d0 = datetime.date.fromisoformat(a.start)
        days = {(d0 + datetime.timedelta(days=i)).isoformat() for i in range(a.days)}
        todo = [r for r in reels + auto.days(a.start, a.days) if r["date"] in days and "mis" not in r]
    # MANIFEST: the hosted manifest; a Reel whose script and renderer haven't changed is not rendered again
    code = code_hash()
    studio_hash = lambda r: auto.reel_hash(r) if r.get("auto") else studio.reel_hash(r)
    done = {}
    mf = os.environ.get("MANIFEST", "")
    if mf and os.path.exists(mf):
        done = {m["id"]: m.get("hash") for m in json.load(open(mf, encoding="utf-8")).get("items", [])}
    todo = [r for r in todo if done.get(r["id"]) != (studio_hash(r) if r.get("studio") else reel_hash(r, code))]
    if not todo:
        print("nothing to render"); return
    os.makedirs(os.path.join(ROOT, "out"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "motion", "public", "audio"), exist_ok=True)
    jobs, made = [], []
    for r in todo:
        if r.get("studio"):
            p = studio.props_for(r)
            jobs.append({"id": r["id"], "props": p, "out": f"../out/{r['id']}.mp4", "cover": f"../out/{r['id']}.jpg", "entry": "src2/index.tsx",
                         "coverFrame": p["durationMs"] / 1000 * 30 * r.get("cover_at", 0.3)})
            made.append({"id": r["id"], "date": r["date"], "slot": r["slot"], "design": r["design"], "caption": r["caption"],
                         "seconds": round(p["durationMs"] / 1000, 1), "hash": studio_hash(r)})
            print(f"voice ready: {r['id']} ({p['durationMs'] / 1000:.1f}s)")
            continue
        p = props_for(r)
        if a.preview:
            p["durationMs"] = min(p["durationMs"], 12000)
        jobs.append({"id": r["id"], "props": p, "out": f"../out/{r['id']}.mp4", "cover": f"../out/{r['id']}.jpg",
                     "coverFrame": max(15, p["lines"][0]["endMs"] / 1000 * 30 - 10)})
        made.append({"id": r["id"], "date": r["date"], "slot": r["slot"], "design": r["design"], "caption": r["caption"],
                     "seconds": round(p["durationMs"] / 1000, 1), "hash": reel_hash(r, code)})
        print(f"voice ready: {r['id']} ({p['durationMs'] / 1000:.1f}s)")
    jf = os.path.join(ROOT, "out", "jobs.json")
    json.dump(jobs, open(jf, "w"))
    subprocess.run(["node", "render.mjs", jf], cwd=os.path.join(ROOT, "motion"), check=True)
    json.dump(made, open(os.path.join(ROOT, "out", "rendered.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
