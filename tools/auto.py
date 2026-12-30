"""Automatic ATSaathi Reels (Amit, 31 Dec 2026): any day from START that has fewer than PER_DAY written scripts is filled from
auto_bank.py, so the channel never runs out as the date moves on. Written scripts (content/studio.json) always come first.

Everything follows from the date alone: the same day always gives the same Reels, on any computer, however far ahead it is asked.
python tools/auto.py list 2027-01-15 20    -> {id: [date, time, hash]}   (what TRIDENT's plan reads)
python tools/auto.py mis 2027-01-01 20     -> the MIS series: which one, on which day and in whose place
python tools/auto.py show 2027-01-15       -> the day's scripts
A made Reel stays as it is when the bank changes; raise VERSION to make every waiting automatic Reel again.
"""
import collections, datetime, functools, json, os, random, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auto_bank as B
import studio

VERSION = 2
START = "2027-01-15"        # the written scripts end on 14 Jan
ENCORE_FROM = "2027-02-12"  # the best-known written Reels may come back from here, at least 4 weeks after they first ran
PER_DAY = 5
GAP, EARLIEST, LATEST = 120, 7 * 60, 23 * 60 + 30   # the same rules as TRIDENT's random times
FREE = "Check your resume free: atsaathi.com (link in bio)"
TAGS = {"hr": "#HRInterview #SalaryNegotiation #JobSearchIndia #CorporateLife #ATSaathi", "resume": "#ResumeTips #ATSResume #JobSearchIndia #Freshers #ATSaathi"}
# Monday to Sunday: an HR trap, two others in turn and two of the MIS series (Excel; merged in by Amit, 31 Dec 2026) every day
MIS = ("mis", "mis")
WEEK = [("trap", "resume", "offer", *MIS), ("trap", "ab", "translate", *MIS), ("trap", "resume", "filter", *MIS), ("trap", "ab", "encore", *MIS),
        ("trap", "resume", "rapid", *MIS), ("trap", "ab", "filter", *MIS), ("trap", "resume", "ab", *MIS)]
ENCORES = ["j01", "s04", "a01", "j03", "s09", "p01", "o03", "s05", "a02", "j05", "s01", "o04", "r03", "s02", "f01", "j04", "r04", "o01"]
# The MIS series starts before the written plan ends: on these days it takes the place (and time) of two Reels already waiting.
# To 4 Jan those are first-style ones and are dropped; the rest are kept and run from 15 Jan, one a day (LATER).
MIS_SWAP = {**{f"2027-01-{d:02d}": (f"2027-01-{d:02d}-0847", f"2027-01-{d:02d}-1847") for d in range(1, 5)},
            "2027-01-05": ("s06", "s03"), "2027-01-06": ("a03", "j02"), "2027-01-07": ("p02", "o02"), "2027-01-08": ("a04", "a05"), "2027-01-09": ("a06", "f03"),
            "2027-01-10": ("p03", "s07"), "2027-01-11": ("s08", "a07"), "2027-01-12": ("a08", "f04"), "2027-01-13": ("r02", "a09"), "2027-01-14": ("a10", "r05")}
LATER = [c for d, two in sorted(MIS_SWAP.items()) if d >= "2027-01-05" for c in two]
MIS_FIRST = 2 * len(MIS_SWAP)   # how many of the series have run before START


def A(k, text=None, **x): return dict(k=k, **({"text": text} if text else {}), **x)
def L(t, *do, say=None, who=None, **x): return dict(t=t, **({"say": say} if say else {}), **({"who": who} if who else {}), do=list(do), **x)


def reel(design, tag, lang, mood, data, lines, cap, tags, cta=FREE):
    return dict(studio=True, design=design, tag=tag, lang=lang, mood=mood, data=data, lines=lines, caption=f"{cap}\n\n{cta}\n\n{TAGS[tags]}")


def an(role): return "an" if role[0] in "AEIO" or role[:3] in ("HR ", "MIS") else "a"


def fill(text, rng):
    """{60-90} -> a number from that range."""
    return re.sub(r"\{(\d+)-(\d+)\}", lambda m: str(rng.randint(int(m[1]), int(m[2]))), text)


def deal(name, size, n):
    """The n-th card of an endless deck of `size` cards: (card, round). Every round has the same shuffled order, so a card
    always rests for a whole round."""
    order = list(range(size)); random.Random(f"deck|{name}").shuffle(order)
    return order[n % size], n // size


# ---------- numbers in Hindi, for the voice ----------
HI = ("शून्य एक दो तीन चार पाँच छह सात आठ नौ दस ग्यारह बारह तेरह चौदह पंद्रह सोलह सत्रह अठारह उन्नीस बीस इक्कीस बाईस तेईस चौबीस पच्चीस छब्बीस सत्ताईस अट्ठाईस उनतीस "
      "तीस इकतीस बत्तीस तैंतीस चौंतीस पैंतीस छत्तीस सैंतीस अड़तीस उनतालीस चालीस इकतालीस बयालीस तैंतालीस चौवालीस पैंतालीस छियालीस सैंतालीस अड़तालीस उनचास पचास "
      "इक्यावन बावन तिरपन चौवन पचपन छप्पन सत्तावन अट्ठावन उनसठ साठ इकसठ बासठ तिरसठ चौंसठ पैंसठ छियासठ सड़सठ अड़सठ उनहत्तर सत्तर इकहत्तर बहत्तर तिहत्तर चौहत्तर पचहत्तर "
      "छिहत्तर सतहत्तर अठहत्तर उनासी अस्सी इक्यासी बयासी तिरासी चौरासी पचासी छियासी सत्तासी अट्ठासी नवासी नब्बे इक्यानवे बानवे तिरानवे चौरानवे पंचानवे छियानवे सत्तानवे अट्ठानवे निन्यानवे").split()


def hindi(n):
    out = []
    for unit, word in ((100000, "लाख"), (1000, "हज़ार"), (100, "सौ")):
        if n >= unit: out.append(f"{HI[n // unit]} {word}"); n %= unit
    return " ".join(out + ([HI[n]] if n else [])) or HI[0]


def inr(n):   # 1234567 -> 12,34,567
    s = str(n); head, tail = s[:-3], s[-3:]
    return re.sub(r"(?<=\d)(?=(\d\d)+$)", ",", head) + "," + tail if head else tail


# ---------- the series: each takes its running number and gives (code, Reel without id and time) ----------
def again(cap, r):   # Instagram skips a caption that is already up
    return cap if not r else f"{('Still true', 'Worth another look', 'Saw this again today', 'Send this to a friend')[(r - 1) % 4]}{f' ({r // 4 + 1})' if r > 4 else ''}: {cap}"


def written():
    return {r["id"].rsplit("-", 1)[1]: r for r in studio.load()}


def s_trap(n, rng):
    old = [f"h{i:02d}" for i in range(1, 17)]
    k, r = n % (len(B.TRAPS) + len(old)), n // (len(B.TRAPS) + len(old))   # the 20 new ones first, then those of 28 Dec to 14 Jan
    if k >= len(B.TRAPS):
        code = old[k - len(B.TRAPS)]; src = written().get(code)
        if src: return code, rerun(src, r + 1)
        k %= len(B.TRAPS)
    lang, hr, wrong, said, stamp, oops, why, better, how, end, cap, who = B.TRAPS[k]
    f = lambda x: (x, None) if isinstance(x, str) else x
    line = lambda x, *do: L(f(x)[0], *do, say=f(x)[1])
    lines = [L(hr, A("in", hr), who="ask"), line(said, A("out", wrong)), line(oops, A("strike"), A("stamp", stamp, good=False)), line(why), line(how, A("better", better)), line(end, A("big", f(end)[0]))]
    return f"t{k + 1:02d}", reel("chat", "HR trap", lang, "tense", dict(who=who), lines, again(cap, r), "hr", "Save this before your next HR call. " + FREE)


def rerun(src, r):
    x = {k: v for k, v in src.items() if k not in ("id", "date", "slot")}
    cap, rest = x["caption"].split("\n", 1)
    return dict(x, caption=again(cap, r) + "\n" + rest)


def s_encore(n, rng):
    k, r = n % len(ENCORES), n // len(ENCORES)
    src = written().get(ENCORES[k])
    return (ENCORES[k], rerun(src, r + 1)) if src else s_ab(n + 36, rng)


def s_later(n, rng):
    """A written Reel that gave its place to the MIS series: it has never run, so its caption stays as written."""
    src = written().get(LATER[n]) if n < len(LATER) else None
    return (LATER[n], {k: v for k, v in src.items() if k not in ("id", "date", "slot")}) if src else s_ab(n + 72, rng)


def s_mis(n, rng):
    return f"mis{MIS_FIRST + n}", dict(mis=MIS_FIRST + n, design="mis", tag="MIS series", lang="en", lines=[], data={}, caption=f"MIS series {MIS_FIRST + n}")


def s_translate(n, rng):
    size = len(B.PHRASES) // 3; r, k = divmod(n, size)
    order = list(range(len(B.PHRASES))); random.Random(f"phrases|{r}").shuffle(order)
    lines = []
    for i in order[k * 3:k * 3 + 3]:
        m, t, s = B.PHRASES[i]; lines += [L(m, A("in", m), who="ask"), L(t, A("means", t), say=s)]
    end = B.PHRASE_ENDS[n % len(B.PHRASE_ENDS)]
    return f"m{n + 1}", reel("chat", "HR translator", "hi", "light", dict(who=("HR", "Recruiter", "Job post")[n % 3]), lines + [L(end[0], A("big", end[0]), say=end[1])],
                             B.PHRASE_CAPS[n % len(B.PHRASE_CAPS)].format(n=n + 1), "hr", "Just for fun, mostly. Which one have you heard? 👇\n\n" + FREE)


def s_resume(n, rng):
    i, r = deal("roles", len(B.ROLES), n); role, tools, weak_skill, pairs = B.ROLES[i]
    a, b = [pairs[(j + r) % 3] for j in (0, 1)]
    years = rng.randint(2, 9)
    data = dict(name=rng.choice(B.NAMES), title=role, keywords=tools,
                sections=[dict(h="Experience", lines=[f"{role}, {2027 - years} to now", a[0], b[0], "Other duties as assigned"]), dict(h="Skills", lines=[weak_skill]), dict(h="Education", lines=[f"Graduate, {2027 - years - 1}"])])
    v = (i + r) % 3
    text = {"0.0": data["sections"][0]["lines"][0], "0.1": a[0], "0.2": b[0], "0.3": "Other duties as assigned", "1.0": weak_skill, "2.0": data["sections"][2]["lines"][0]}
    found = lambda: sum(k.lower() in " ".join([role, *text.values()]).lower() for k in tools)
    before = found(); fa, fb, fs = fill(a[1], rng), fill(b[1], rng), ", ".join(tools[:4])
    text.update({"0.1": fa, "0.2": fb, "0.3": "", "1.0": fs}); after = found()
    lines = [L((f"{role}. Good at the job. Weak resume.", "This resume is hiding a good candidate.", "Let's fix this resume in 20 seconds.")[v], A("found", n=before, of=len(tools), id="all", **{"from": 0})),
             L((f"{a[0]}. How much? How many?", f"{a[0]}. That could be anyone.", f"{a[0]}. And then what happened?")[v], A("circle", id="0.1")),
             L(("There it is.", "Now it's you.", "Say the result.")[v], A("fix", fa, id="0.1")),
             L(("Same for the next line.", "One more number.", "Do it again.")[v], A("fix", fb, id="0.2")),
             L("Other duties? Delete.", A("strike", id="0.3")),
             L(("Name the tools they search for.", "Write the tool, not the feeling.", "Use the words from the job post.")[v], A("fix", fs, id="1.0")),
             L(("Same person. Better page.", "Same work. Better words.", "Nothing invented. Just said clearly.")[v], A("found", n=after, of=len(tools), id="all", **{"from": before})),
             L("Check yours free. Link in bio.", A("big", ("What does yours score?", "How many would yours match?", "Is yours hiding you too?")[v]))]
    cap = (f"{role}: the same person, before and after", f"{an(role).capitalize()} {role} resume, fixed line by line", f"{role}? Write your resume like this")[v]
    return f"b{i + 1:02d}", reel("resume", "Before and after", "en", ("light", "tense")[n % 2], data, lines, again(cap, r), "resume")


def s_ab(n, rng):
    i, r = deal("roles", len(B.ROLES), n + 12); role, tools, weak_skill, pairs = B.ROLES[i]
    kind, good = (i + r) % 2, rng.randint(0, 1); v = rng.randint(0, 2)
    if kind:
        w, s = pairs[r // 2 % 3]; bad, best = w, fill(s, rng); q = f"{role}: which line gets the call?"
        why, say = (("Duty vs result", "One is a duty. The other is a result."), ("The number is the proof", "The number is the proof."), ("Anyone vs you", "Anyone can write the other one."))[v]
        cap = f"{role} resume: A or B?"
    else:
        bad, best = ["Skills", weak_skill], ["Skills", ", ".join(tools[:3])]; q = f"{role}: which skills get found?"
        why, say = (("Tools can be searched", "Recruiters search for the tool's name."), ("Exact words win", "The exact words get found."), ("Name the tool", "Nobody searches for the other one."))[v]
        cap = f"Hiring {an(role)} {role}: which skills line gets found?"
    end = ("Fix one line today.", "What does yours say?", "Send this to someone applying.")[(i + r) % 3]
    items = [bad, best] if good else [best, bad]
    return f"c{i + 1:02d}{'xl'[kind]}", reel("ab", "Which gets the call?", "en", "tense", dict(q=q, items=items), [L(q + " A, or B?"), L("", A("timer", n=3), hold=2.35), L(f"{'AB'[good]}.", A("win", n=good)), L(say, A("why", why)), L(end)],
                                           again(cap, r // 2), "resume", "A or B? Comment before you see the answer 👇\n\n" + FREE)


def s_filter(n, rng):
    i, r = deal("roles", len(B.ROLES), n + 24); role, tools, weak_skill, _ = B.ROLES[i]; t1, t2 = tools[:2]
    total, left2 = rng.randint(140, 480), rng.randint(6, 19); left1 = round(total * rng.uniform(.22, .38))
    names = rng.sample(B.FIRST, 4); win = (i + r) % 3 == 0   # every third time you are still there at the end
    you = dict(name="You", skills=", ".join(tools[:3]) if win else weak_skill, you=True, **({} if win else {"out": 1}))
    rows = [dict(name=names[0], skills=tools[3], out=1), dict(name=names[1], skills=f"{t1}, {t2}, {tools[2]}"), dict(name=names[2], skills=t1, out=2), dict(name=names[3], skills=f"{t1}, {t2}")]
    rows.insert(rng.randint(1, 3), you)
    both = f"{t1} + {t2}"
    if win:
        lines = [L(f"{total} people applied. So did you."), L(f"Filter one. {t1}.", A("filter", t1, left=left1)), L("Still here."), L(f"Filter two. {t2}.", A("filter", both, left=left2)),
                 L("Still here. You wrote the exact words.", A("stamp", f"In the top {left2}")), L("Would you survive the filter?", A("big", "Would you survive?"))]
        lang, cap = "en", f"{role}: {total} applied, {left2} left. Are you one of them?"
    else:
        lines = [L(f"Ek job. {total} log.", say=f"एक job. {hindi(total)} लोग।"), L("Aap yeh kaam roz karte ho.", say="आप यह काम रोज़ करते हो।"), L(f"Recruiter ne likha: {t1}.", A("filter", t1, left=left1), say=f"Recruiter ने लिखा, {t1}."),
                 L("Aur aap gaye.", A("stamp", "You're out", good=False), say="और आप गए।"), L(f"Resume mein likha tha: {weak_skill.lower()}.", say=f"Resume में लिखा था, {weak_skill.lower()}."),
                 L(f"Phir {t2}. Bache {left2}.", A("filter", both, left=left2), say=f"फिर {t2}. बचे {hindi(left2)}।"), L("Tool ka naam likho, agar aata hai.", A("big", "Tool ka naam likha hai?"), say="Tool का नाम लिखो, अगर आता है।")]
        lang, cap = "hi", f"{role}: {total} applied. Why you didn't make the {left2}."
    return f"f{i + 1:02d}", reel("filter", "Inside the recruiter's screen", lang, "tense", dict(role=role, total=total, rows=rows), lines, cap, "resume", "Example screen with invented people. Real systems differ.\n\n" + FREE)


OFFERS = [(l, v) for v in (10, 15, 20) for l in (4, 5, 7, 8, 9, 10, 11, 13, 15, 16, 18, 20, 24)]


def s_offer(n, rng):
    """CTC -> monthly pay before tax. Basic = half of CTC, PF 12% of basic from each side, gratuity 4.81% of basic (the same worked example as o01 and o02)."""
    i, r = deal("offers", len(OFFERS), n); lakh, var = OFFERS[i]; ctc = lakh * 100000
    pf, grat = round(ctc * .06), round(ctc * .02405)
    rows = [[f"Variable pay, {var}%", ctc * var // 100], ["Employer PF", pf], ["Gratuity", grat], ["Your PF", pf]]
    month = round((ctc - sum(x[1] for x in rows)) / 12 / 100) * 100; naive = round(ctc / 12 / 1000)
    v = (i + r) % 2
    lines = [L(f"{lakh} lakh ka offer. Mahine ka {naive} hazaar?", say=f"{HI[lakh]} लाख का offer. महीने का {hindi(naive * 1000)}?", hold=1.5),
             L(("Pehle variable hatao.", "Variable. Target pe depend hai.")[v], A("cut", i=0), say=("पहले variable हटाओ।", "Variable. Target पे depend है।")[v]), L("Phir company ka PF.", A("cut", i=1), say="फिर company का P F."),
             L("Gratuity. Abhi nahi milegi.", A("cut", i=2), say="Gratuity. अभी नहीं मिलेगी।"), L("Aur aapka apna PF.", A("cut", i=3), say="और आपका अपना P F."),
             L(f"Bacha lagbhag {inr(month)}.", A("total", label="Per month, about", value=month), say=f"बचा, लगभग {hindi(month)}।"),
             L(*(("Tax abhi baaki hai", A("big", "Tax abhi baaki hai")) if v else ("HR se monthly breakup maango", A("big", "HR se monthly breakup maango"))), say="Tax अभी बाकी है।" if v else "H R से monthly breakup माँगो।")]
    cap = f"₹{lakh} LPA with {var}% variable: what reaches you each month" if v else f"₹{lakh} LPA is not ₹{naive},000 a month ({var}% variable)"
    return f"p{lakh}v{var}", reel("offer", "Offer detective", "hi", "tense", dict(title="Offer letter", label="CTC per year", total=ctc, rows=rows), lines, again(cap, r), "hr",
                                  "Worked example, before income tax. Your split can differ, so ask HR for the monthly breakup.\n\n" + FREE)


def s_rapid(n, rng):
    half = len(B.GOOD) // 2; r, k = divmod(n, half)
    pick = []
    for name, cards, ok in (("good", B.GOOD, True), ("bad", B.BAD, False)):
        order = list(range(len(cards))); random.Random(f"rapid|{name}|{r}").shuffle(order)
        pick += [(cards[j], ok) for j in order[k * 2:k * 2 + 2]]
    bad = pick[2][0][0][0].split()[0]
    bad = pick[3][0][0][0].split()[0] if bad == "RESUME" else bad
    rng.shuffle(pick)
    lines = [L("Shortlist or reject? Four resumes.", A("card", i=0), hold=1.4)]
    for i, ((card, why, say), ok) in enumerate(pick):
        if i: lines.append(L(("Next.", "Next one.", "Last one.")[i - 1], A("card", i=i), hold=1.25))
        lines.append(L(say, A("verdict", ok=ok, why=why)))
    return f"q{n + 1}", reel("rapid", "Shortlist or reject?", "en", "tense", dict(cards=[c[0] for c, _ in pick]), lines + [L(B.RAPID_ENDS[n % 4])], again(B.RAPID_CAPS[n % 4].format(n=n + 1, bad=bad), r if n % 4 > 1 else 0), "resume", "How many did you get right? 👇\n\n" + FREE)


SERIES = {"trap": s_trap, "resume": s_resume, "ab": s_ab, "filter": s_filter, "offer": s_offer, "translate": s_translate, "rapid": s_rapid, "encore": s_encore, "later": s_later, "mis": s_mis}


# ---------- the calendar ----------
def menu(d):
    """The day's five series, in the order they are posted."""
    m = [("ab" if x == "encore" and d.isoformat() < ENCORE_FROM else x) for x in WEEK[d.weekday()]]
    if 0 <= (d - datetime.date.fromisoformat(START)).days < len(LATER): m[2] = "later"
    random.Random(f"order|{d}").shuffle(m)
    return m


@functools.lru_cache(maxsize=None)
def counts(date):
    """How many Reels of each series the days before `date` hold (days with written scripts count too: numbers must not shift)."""
    d0, d, c = datetime.date.fromisoformat(START), datetime.date.fromisoformat(date), collections.Counter()
    for i in range((d - d0).days):
        c.update(menu(d0 + datetime.timedelta(days=i)))
    return c


def times(date):
    rng = random.Random(f"auto|{date}")
    while True:
        t = sorted(rng.randint(EARLIEST, LATEST) for _ in range(PER_DAY))
        if all(b - a >= GAP for a, b in zip(t, t[1:])): return t


def day(date):
    """The day's automatic Reels: PER_DAY less the written ones, at the times furthest from them."""
    if date < START: return []
    taken = [int(r["slot"][:2]) * 60 + int(r["slot"][2:]) for r in studio.load() if r["date"] == date]
    room = PER_DAY - len(taken)
    if room <= 0: return []
    c, out = collections.Counter(counts(date)), []
    for k, (m, name) in enumerate(zip(times(date), menu(datetime.date.fromisoformat(date)))):
        code, r = SERIES[name](c[name], random.Random(f"{date}|{k}")); c[name] += 1
        out.append((min((abs(m - x) for x in taken), default=9999), dict(r, id=f"{date}-auto{k + 1}-{code}", auto=True, date=date, slot=f"{m // 60:02d}{m % 60:02d}")))
    keep = sorted(sorted(out, key=lambda x: -x[0])[:room], key=lambda x: x[1]["slot"]) if taken else out
    return [r for gap, r in keep if gap >= 45]


def days(start, n):
    d0 = datetime.date.fromisoformat(start)
    return [r for i in range(n) for r in day((d0 + datetime.timedelta(days=i)).isoformat())]


def mis_days(start, n):
    """The MIS series (drawn by ops-dashboard/excellab, engine/mis.py): [{date, n, swap: id of the Reel it replaces} or {date, n, slot, id}]."""
    d0, out, ids = datetime.date.fromisoformat(start), [], {r["id"].rsplit("-", 1)[1]: r["id"] for r in studio.load()}
    for i in range(n):
        date = (d0 + datetime.timedelta(days=i)).isoformat()
        if date in MIS_SWAP:
            first = 2 * sorted(MIS_SWAP).index(date)
            out += [dict(date=date, n=first + k, swap=ids.get(c, c)) for k, c in enumerate(MIS_SWAP[date])]
    return out + [dict(date=r["date"], n=r["mis"], slot=r["slot"], id=r["id"]) for r in days(start, n) if "mis" in r]


def by_ids(ids):
    return [r for d in sorted({i[:10] for i in ids if "-auto" in i}) for r in day(d) if r["id"] in ids]


def reel_hash(r):
    return f"auto{VERSION}"   # the same for every one on purpose: a change to the bank or the engine never re-makes what is waiting


if __name__ == "__main__":
    if sys.argv[1] == "list":
        print(json.dumps({r["id"]: [r["date"], r["slot"], reel_hash(r)] for r in days(sys.argv[2], int(sys.argv[3]))}))
    elif sys.argv[1] == "mis":
        print(json.dumps(mis_days(sys.argv[2], int(sys.argv[3]))))
    else:
        sys.stdout.reconfigure(encoding="utf-8")
        print(json.dumps(day(sys.argv[2]), ensure_ascii=False, indent=1))
