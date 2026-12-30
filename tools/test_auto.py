"""Checks on a year of automatic Reels (tools/auto.py): python tools/test_auto.py"""
import collections, datetime, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auto

HINDI = re.compile(r"[\u0900-\u097F]")
R = auto.days(auto.START, 365); last, seen, bad = {}, collections.Counter(), []
def check(ok, r, what):
    if not ok: bad.append((r["id"], what))
assert len(R) == 365 * auto.PER_DAY == len({r["id"] for r in R}), len(R)
OLD = auto.written(); again = lambda r: r["lines"] == OLD.get(r["id"].rsplit("-", 1)[1], {}).get("lines")   # written by hand, checked when made
for r in R:
    if "mis" in r: continue
    d = datetime.date.fromisoformat(r["date"]); cap = r["caption"].split("\n")[0]; data = r["data"]; acts = [a for l in r["lines"] for a in l["do"]]
    check(cap not in last or (d - last[cap]).days > 45, r, f"caption again after {(d - last.get(cap, d)).days} days: {cap}"); last[cap] = d
    check("{" not in str(data) + str(r["lines"]).replace("{'", "") .replace("[{", "") or r["design"], r, "unfilled")
    check(not re.search(r"\{\d", str(r)), r, "range left in the text")
    for l in r["lines"]:
        check(not HINDI.search(l["t"]), r, "Devanagari subtitle"); check(r["lang"] == "en" or l.get("say") or l.get("who") == "ask" or not l["t"], r, "no Hindi voice line: " + l["t"])
    if r["design"] == "resume" and "-b" in r["id"]:
        for s in data["sections"]:
            for x in s["lines"]: check(len(x) <= 48, r, "long line " + x)
        f = [a for a in acts if a["k"] == "found"]; check(f[0]["n"] <= 1 and f[1]["n"] >= 4, r, f"keywords {f[0]['n']} -> {f[1]['n']}")
        for a in acts:
            if a["k"] == "fix": check(len(a["text"]) <= 52, r, "long fix " + a["text"])
    if r["design"] == "filter" and not again(r):
        t = [a for a in acts if a["k"] == "filter"]; check(len(t[1]["text"]) <= 27, r, "long filter " + t[1]["text"]); check(data["total"] > t[0]["left"] > t[1]["left"], r, "counts")
        for x in data["rows"]:
            check(len(x["skills"]) <= 42, r, "long skills " + x["skills"])
            gone = x.get("out"); has = [w.lower() in x["skills"].lower() for w in t[1]["text"].split(" + ")]
            check((not gone and all(has)) or (gone == 1 and not has[0]) or (gone == 2 and has[0] and not has[1]), r, f"wrong row {x}")
    if r["design"] == "offer" and "-p" in r["id"]:
        tot = next(a for a in acts if a["k"] == "total")["value"]; check(abs(tot * 12 - (data["total"] - sum(x[1] for x in data["rows"]))) <= 600, r, "offer sum")
    if r["design"] == "rapid":
        for c in data["cards"]:
            for x in c: check(len(x) <= 32, r, "long card " + x)
for date in {r["date"] for r in R}:
    t = sorted(int(r["slot"][:2]) * 60 + int(r["slot"][2:]) for r in R if r["date"] == date)
    assert all(b - a >= auto.GAP for a, b in zip(t, t[1:])) and t[0] >= auto.EARLIEST and t[-1] <= auto.LATEST, date
content = lambda r: str([r["lines"], r["data"]]); last = {}
for r in R:
    if "mis" in r: continue
    c, d = content(r), datetime.date.fromisoformat(r["date"]); check(c not in last or (d - last[c]).days >= 28, r, f"same Reel after {(d - last.get(c, d)).days} days"); last[c] = d
M = auto.mis_days("2027-01-01", 120)
assert [m["n"] for m in sorted(M, key=lambda m: m["n"])] == list(range(240)) and all(sum(x["date"] == m["date"] for x in M) == 2 for m in M), "MIS series: 2 a day, none skipped"
ran = [r["id"].rsplit("-", 1)[1] for r in R if r["date"] <= "2027-02-03"]
assert all(ran.count(c) == 1 for c in auto.LATER), "every displaced Reel runs once"
assert auto.day("2027-03-01") == auto.days("2027-02-20", 20)[45:50] and len(auto.HI) == 100
first30 = len({r["mis"] if "mis" in r else content(r) for r in R[:250]})
for b in bad[:60]: print("BAD", *b)
print(len(R), "Reels;", len(bad), "problems;", first30, "different in the first 50 days;", dict(collections.Counter(r["design"] for r in R)))
sys.exit(bool(bad))
