"""Host rendered Reels on the `media` branch (one commit, history replaced each run) and write manifest.json.

python tools/publish_media.py media/   (media/ = checkout of the media branch, may be empty)
Keeps Reels dated from yesterday onwards, adds out/*.mp4 from this run, then:
  commit 1: the files; commit 2: manifest.json with jsDelivr URLs pinned to commit 1 (Instagram fetches these).
"""
import datetime, json, os, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.environ.get("GITHUB_REPOSITORY", "surelynotevil/atsaathi-reels")
MEDIA = os.path.abspath(sys.argv[1])
IST = datetime.timezone(datetime.timedelta(hours=5, minutes=30))
keep_from = (datetime.datetime.now(IST).date() - datetime.timedelta(days=1)).isoformat()


def git(*a, cwd=MEDIA):
    return subprocess.run(["git", *a], cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


old = {}
mf = os.path.join(MEDIA, "manifest.json")
if os.path.exists(mf):
    old = {m["id"]: m for m in json.load(open(mf, encoding="utf-8")).get("items", [])}
new = {m["id"]: m for m in json.load(open(os.path.join(ROOT, "out", "rendered.json")))} if os.path.exists(os.path.join(ROOT, "out", "rendered.json")) else {}
if not new:
    print("nothing new to host"); sys.exit(0)

stage = os.path.join(ROOT, "out", "stage")
shutil.rmtree(stage, ignore_errors=True); os.makedirs(os.path.join(stage, "reels"))
items = {}
for i, m in old.items():
    if m["date"] >= keep_from and i not in new and os.path.exists(os.path.join(MEDIA, "reels", f"{i}.mp4")):
        for ext in ("mp4", "jpg"):
            shutil.copy(os.path.join(MEDIA, "reels", f"{i}.{ext}"), os.path.join(stage, "reels"))
        items[i] = m
for i, m in new.items():
    for ext in ("mp4", "jpg"):
        shutil.copy(os.path.join(ROOT, "out", f"{i}.{ext}"), os.path.join(stage, "reels"))
    items[i] = m

# fresh orphan history in the media checkout
os.makedirs(MEDIA, exist_ok=True)
if not os.path.exists(os.path.join(MEDIA, ".git")):
    git("init", "-q"); git("remote", "add", "origin", f"https://github.com/{REPO}")
git("checkout", "-q", "--orphan", "tmp-media")
subprocess.run(["git", "rm", "-rqf", "--ignore-unmatch", "."], cwd=MEDIA, check=True)
for f in os.listdir(MEDIA):
    if f != ".git":
        p = os.path.join(MEDIA, f); shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
shutil.copytree(os.path.join(stage, "reels"), os.path.join(MEDIA, "reels"))
git("add", "-A"); git("-c", "user.name=atsaathi-bot", "-c", "user.email=atsaathi-bot@users.noreply.github.com", "commit", "-qm", "Reels")
sha = git("rev-parse", "HEAD")
for i, m in items.items():
    m["video"] = f"https://cdn.jsdelivr.net/gh/{REPO}@{sha}/reels/{i}.mp4"
    m["cover"] = f"https://cdn.jsdelivr.net/gh/{REPO}@{sha}/reels/{i}.jpg"
    m["video_raw"] = f"https://raw.githubusercontent.com/{REPO}/{sha}/reels/{i}.mp4"
    m["cover_raw"] = f"https://raw.githubusercontent.com/{REPO}/{sha}/reels/{i}.jpg"
out = {"updated": datetime.datetime.now(IST).isoformat(timespec="minutes"), "items": sorted(items.values(), key=lambda m: m["id"])}
json.dump(out, open(mf, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
git("add", "manifest.json"); git("-c", "user.name=atsaathi-bot", "-c", "user.email=atsaathi-bot@users.noreply.github.com", "commit", "-qm", "Manifest")
git("branch", "-M", "media")
print(f"hosting {len(items)} Reels ({len(new)} new) at {sha[:7]}")
