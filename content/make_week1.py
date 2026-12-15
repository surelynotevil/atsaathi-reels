"""Week 1 (20-26 Dec 2026) Reel scripts -> content/reels.json. Pure English, hook first, ~45-60 s each.
Beats drive the animation: myth/fact/tip, timer/hl/weak, found/missing/score, before/after. The CTA line is added by render.py."""
import json, os

TAGS = "#ATSResume #ResumeTips #JobSearchIndia #ATSaathi #CareerTips #JobsInIndia #Naukri #LinkedInIndia"
SLOTS = {"myth": "0847", "six": "1317", "scan": "1847", "ba": "2137"}
R = []


def add(date, design, hook, lines, data, caption):
    R.append({"id": f"{date}-{SLOTS[design]}", "date": date, "slot": SLOTS[design], "design": design, "hook": hook,
              "lines": [{"t": t, "beat": b} if b else {"t": t} for t, b in lines], "data": data,
              "caption": caption + "\n\nFree ATS check → atsaathi.com (link in bio)\n\n" + TAGS})


def myth(date, hook, say_hook, m, f, tip, why, how, cap):
    add(date, "myth", hook, [(say_hook, "hook"), ("Myth: " + m, "myth")] + [(x, None) for x in why] +
        [("Fact: " + f, "fact")] + [(x, None) for x in how] + [("Do this: " + tip, "tip")],
        {"myth": m, "fact": f, "tip": tip}, cap)


def six(date, hook, say_hook, title, hl, weak, intro, good, bad, fix, cap):
    add(date, "six", hook, [(say_hook, "hook"), (intro, "timer"), ("In those six seconds, a recruiter looks at only a few things.", None)] +
        [(good, "hl")] + [(x, None) for x in bad[:1]] + [(bad[1], "weak")] + [(x, None) for x in fix],
        {"title": title, "highlight": hl, "weak": weak}, cap)


def scan(date, role, hook, say_hook, found, missing, f0, f1, lines_mid, cap):
    add(date, "scan", hook, [(say_hook, "hook"), (f"Let's scan a real {role.lower()} resume against a typical job description.", None),
        (f"It has {', '.join(found[:-1])} and {found[-1]}. Good.", "found"),
        (f"But it is missing {', '.join(missing[:-1])} and {missing[-1]}.", "missing")] + [(x, None) for x in lines_mid] +
        [(f"Add the missing skills you really have, in the job's exact words, and the match goes from {f0} to {f1} percent.", "score")],
        {"role": role, "found": found, "missing": missing, "scoreFrom": f0, "scoreTo": f1}, cap)


def ba(date, hook, say_hook, title, before, after, f0, f1, problem, fix, cap):
    add(date, "ba", hook, [(say_hook, "hook"), ("Here's the before.", "before")] + [(x, None) for x in problem] +
        [("Now the after.", "after")] + [(x, None) for x in fix] + [(f"Same person, same experience. The match went from {f0} to {f1} percent.", None)],
        {"title": title, "before": before, "after": after, "scoreFrom": f0, "scoreTo": f1}, cap)


# ---------------- Sun 20 Dec ----------------
myth("2026-12-20", "Two-column resume?|Think again", "Your stylish two-column resume could be hurting you.",
     "A two-column design stands out", "Many ATS read columns out of order",
     "use one column, simple headings",
     ["It looks great to a human eye.", "But most companies run your resume through software before any human sees it."],
     ["The software reads left to right, line by line, so your skills can get mixed into your job history.",
      "Your best keywords end up in the wrong place, or get missed completely."],
     "Two-column resumes look smart, but many applicant tracking systems read them in the wrong order. Keep it to one column.")
six("2026-12-20", "6 seconds.|That's all you get", "Six seconds. That's how long a recruiter spends on your resume.",
    "What recruiters see first", ["name", "titles", "companies", "dates"], ["summary"],
    "Watch the clock. This is the first quick scan of your resume.",
    "Your name, your latest job title, the company and the dates.",
    ["Everything else is a quick glance at best.", "A long paragraph summary at the top usually gets skipped."],
    ["So put your strongest job title and company right at the top.", "Make the first three lines do the selling."],
    "Recruiters often decide in seconds. Make your top three lines count: title, company, dates.")
scan("2026-12-20", "Data analyst", "Data analyst?|Check these keywords", "Data analysts, your resume might be missing the words that matter.",
     ["Excel", "SQL", "Dashboards"], ["Power BI", "Python", "Stakeholder reporting"], 52, 84,
     ["The software doesn't know you used Power BI unless your resume says Power BI.",
      "Writing 'BI tools' or 'visualisation software' is not the same keyword."],
     "Data analyst job posts in India keep asking for the same skills. Is your resume using the exact words?")
ba("2026-12-20", "Fresher resume|makeover", "Fresher? Your resume is probably saying nothing.",
   "Fresher resume", ["Hardworking and motivated individual", "Good communication skills", "Seeking a challenging role"],
   ["Built a sales dashboard in Excel for a 3-month college project", "Python and SQL: 2 certified courses, 1 live project",
    "Led a 5-member team for the college tech fest"], 38, 81,
   ["Hardworking, good communication, seeking a challenging role.", "Every fresher writes this. The software finds no skills in it, and a recruiter learns nothing."],
   ["Swap adjectives for proof.", "A project, a tool you used, and a number. That's what both the software and the recruiter look for."],
   "Freshers: drop the adjectives, add projects, tools and numbers. Here's a before and after.")

# ---------------- Mon 21 Dec ----------------
myth("2026-12-21", "Any PDF works?|Not always", "Not every PDF resume can be read by an ATS.",
     "Any PDF is ATS friendly", "Scanned or image PDFs can't be read",
     "export your PDF from Word or Google Docs",
     ["A PDF made from Word or Google Docs is usually fine.", "But a scanned copy, or a resume designed as an image, is just a picture."],
     ["The software can't read words inside a picture.", "So your resume reaches the system completely blank."],
     "Scanned and image-based PDFs look fine to you but read as blank to the software. Export a text PDF instead.")
six("2026-12-21", "Your job title|is doing the work", "Your job title gets more attention than anything else on your resume.",
    "Your job titles", ["titles"], ["summary"],
    "Start the clock. A recruiter is scanning your resume right now.",
    "The first thing their eyes land on is your job title.",
    ["If your title is an internal name nobody outside your company understands, they move on.", "Titles like 'Associate Two' or 'Team Member' tell them nothing."],
    ["Use the common market title for your role, like Business Analyst or Customer Support Executive.",
     "If your official title is unusual, add the common one in brackets."],
     "Recruiters scan job titles first. If yours is an internal code name, add the market-standard title in brackets.")
scan("2026-12-21", "Java developer", "Java developer?|Scan this", "Java developers, one missing keyword can push you down the list.",
     ["Java", "Spring Boot", "REST APIs"], ["Microservices", "AWS", "Docker"], 55, 86,
     ["Many job posts now ask for cloud and containers along with Java.",
      "If you've worked with them, name them clearly in your experience, not just in a skills list."],
     "Java developer resumes often miss Microservices, AWS and Docker. If you've used them, say so in the job's words.")
ba("2026-12-21", "Stop writing|'responsible for'", "Stop starting your bullets with 'responsible for'.",
   "Bullets that show impact", ["Responsible for handling customer queries", "Responsible for reports", "Responsible for team coordination"],
   ["Resolved 60+ customer queries a day with 95% satisfaction", "Automated weekly MIS reports in Excel, saving 4 hours a week",
    "Coordinated a 6-member team across 2 shifts"], 44, 79,
   ["Responsible for tells them your duty. It doesn't tell them what you achieved.", "And it wastes the first words of every line."],
   ["Start with an action verb, then add a number.", "Resolved, automated, coordinated. Then how many, how much, how fast."],
   "'Responsible for' describes a job. Action verbs plus numbers describe you. Before and after inside.")

# ---------------- Tue 22 Dec ----------------
myth("2026-12-22", "Longer resume =|more experience?", "A longer resume does not make you look more experienced.",
     "A longer resume shows more experience", "Recruiters want relevant, not more",
     "keep it to one or two pages",
     ["Four pages feels impressive when you write it.", "But a recruiter has dozens of resumes to get through."],
     ["Old, unrelated jobs bury the work that actually matches this role.", "One page for freshers, two pages for most experienced people is plenty."],
     "Length isn't strength. Cut old and unrelated details, keep what matches the job.")
six("2026-12-22", "Numbers get|noticed", "Recruiters' eyes jump to one thing in your bullets: numbers.",
    "Numbers in bullets", ["numbers", "titles"], ["skills"],
    "The clock is running. Watch where the eyes go.",
    "Digits stand out on a page full of words, so numbers get read first.",
    ["A bullet with no number blends into the rest.", "And a skills list with no proof behind it gets skimmed past."],
    ["Add a number to every bullet you can: people, money, time, percentages.",
     "Even rough numbers like 'around 50 clients' are better than none."],
     "Numbers stop the scroll on a resume too. Add one to every bullet you can.")
scan("2026-12-22", "HR executive", "HR executive?|Missing these?", "HR executives, your resume might be missing what recruiters search for.",
     ["Recruitment", "Onboarding", "Payroll"], ["HRMS", "Employee engagement", "Statutory compliance"], 50, 82,
     ["HR job posts often ask for the HR software and compliance work you do every day.",
      "If you've handled PF, ESI or an HRMS tool, name it."],
     "HR resumes often skip HRMS, engagement and compliance. If you do it, write it.")
ba("2026-12-22", "4 pages →|2 pages", "Your four-page resume is losing you interviews.",
   "4 pages → 2 pages", ["Full details of a 2009 first job", "Every training course ever done", "Hobbies, father's name, marital status"],
   ["Last 8-10 years in detail, older roles in one line each", "Only certifications that match the role",
    "Personal details limited to contact and LinkedIn"], 47, 80,
   ["Fifteen years of everything.", "The good stuff is on page three, where nobody reaches."],
   ["Keep the last ten years in detail.", "Older roles get one line each.", "Personal details like father's name and marital status come out."],
   "Senior resumes don't need every year. Here's how we cut four pages to two.")

# ---------------- Wed 23 Dec ----------------
myth("2026-12-23", "Objective|statement? Skip it", "That objective statement at the top of your resume? Skip it.",
     "Every resume needs an objective", "A summary of your value works better",
     "write a two-line summary with your role and top skills",
     ["'Seeking a challenging position in a reputed organisation.'", "Recruiters have read this line thousands of times."],
     ["It says what you want, not what you offer.", "A short summary with your title, years and top skills does far more work."],
     "Objective statements talk about what you want. Recruiters want to know what you offer.")
six("2026-12-23", "The top third|decides it", "The top third of page one decides if the rest gets read.",
    "The top third of page 1", ["name", "summary", "titles"], ["education"],
    "Start the timer. Here's where the six seconds go.",
    "Your name, a two-line summary and your latest role. That's the top third.",
    ["If that space is filled with an address block or an objective, you've lost it.", "Education at the top only makes sense for freshers."],
    ["Put a sharp two-line summary and your current role right under your name.", "Move education lower once you have work experience."],
     "Most of the decision happens in the top third of page one. Use it for your best stuff.")
scan("2026-12-23", "Sales executive", "Sales executive?|Scan your resume", "Sales executives, targets you hit mean nothing if the software can't find them.",
     ["B2B sales", "Lead generation", "Client relationships"], ["CRM", "Target achievement", "Pipeline management"], 49, 83,
     ["Sales job posts ask for CRM tools and pipeline work by name.",
      "Write the CRM you used, and your target numbers, like 120 percent of quarterly target."],
     "Sales resumes need the CRM name and real target numbers. Here's a scan.")
ba("2026-12-23", "Skills soup →|clean skills", "Is your skills section just a long list of everything?",
   "Skills section cleanup", ["MS Office, teamwork, Java, leadership, Excel, hardworking, SQL, Tally, punctual"],
   ["Tools: Excel (pivot tables), SQL, Tally", "Programming: Java (basics)", "Strengths shown in experience, not listed"], 45, 78,
   ["Tools, soft skills and adjectives, all mixed together.", "The software finds a few keywords, and the recruiter finds noise."],
   ["Group your tools.", "Add the level where it matters.", "And show soft skills through your experience instead of listing them."],
   "A messy skills list hides your real tools. Group them, and show soft skills in your experience.")

# ---------------- Thu 24 Dec ----------------
myth("2026-12-24", "Photo on your|resume?", "Should you put your photo on your resume?",
     "A photo makes your resume personal", "Most roles don't need one",
     "leave the photo out unless the job asks for it",
     ["In India, many people still add a passport photo at the top.", "But it takes space and adds nothing to your skills."],
     ["A photo can also break how some systems read the page.", "Most private-sector jobs don't ask for one."],
     "Unless a job asks for a photo, leave it out. Use that space for skills.")
six("2026-12-24", "Where are|your skills?", "Recruiters are looking for your skills. Can they find them?",
    "Where your skills section sits", ["skills", "titles"], ["education"],
    "Six seconds on the clock. Watch where the eyes go.",
    "After your title, they look for the skills that match the job.",
    ["If your skills are hidden at the very bottom, they may never reach them.", "And a list of soft skills isn't what they're looking for."],
    ["Put a short skills section near the top, with the tools from the job description.", "Keep it to the tools and skills you'd be happy to be tested on."],
     "If the skills a recruiter wants are at the bottom of page two, they may never see them.")
scan("2026-12-24", "Customer support", "Customer support?|Check this", "Customer support professionals, your resume might be missing these words.",
     ["Customer queries", "Email support", "Escalations"], ["CRM", "CSAT", "SLA"], 51, 84,
     ["Support job posts often ask for the metrics you already work with.",
      "Your CSAT score, your response time against SLA. Put the numbers in."],
     "Support resumes often skip CSAT, SLA and CRM tools. These are the words recruiters search for.")
ba("2026-12-24", "Career switch|resume", "Switching careers? Don't send your old resume.",
   "Career switch resume", ["8 years in banking operations", "Handled branch audits", "Customer service excellence"],
   ["Analysed branch data to cut audit issues by 30%", "Built Excel trackers used by 12 branches",
    "Data analytics certification + 2 portfolio projects"], 36, 72,
   ["Every line talks about the old job.", "The new recruiter can't see why you fit."],
   ["Pull out the parts of your old job that match the new one.", "Then add proof you've built for the new field: a course, a project, a portfolio."],
   "Changing fields? Rewrite your old experience in the language of the new job.")

# ---------------- Fri 25 Dec ----------------
myth("2026-12-25", "Hidden white|keywords?", "Hiding keywords in white text won't trick the system.",
     "Hidden white-text keywords beat the ATS", "It can get your resume flagged",
     "use real keywords in real sentences",
     ["Some people paste the whole job description in white text.", "They think the software will see a perfect match."],
     ["Many systems show the plain text to the recruiter, white text included.", "It looks like cheating, and that's the end of that application."],
     "White-text keyword stuffing is easy to spot. Put real keywords in real sentences instead.")
six("2026-12-25", "Gaps in your|resume?", "Got a gap in your resume? Here's how a recruiter sees it.",
    "Employment gaps", ["dates", "titles"], ["dates"],
    "The clock is running. This is a quick scan.",
    "Dates sit right next to job titles, so gaps get noticed fast.",
    ["An unexplained gap makes them guess.", "And guessing rarely goes in your favour."],
    ["Add one honest line for the gap: a course, caregiving, a break, freelance work.", "A short, plain reason is enough."],
     "Recruiters notice gaps quickly. One honest line is better than leaving them guessing.")
scan("2026-12-25", "Business analyst", "Business analyst?|Scan this", "Business analysts, does your resume speak the job post's language?",
     ["Requirements gathering", "Excel", "Stakeholder meetings"], ["User stories", "JIRA", "Process mapping"], 53, 85,
     ["Business analyst posts often ask for agile words and tools by name.",
      "If you've written user stories or mapped processes, use those exact words."],
     "BA resumes often miss user stories, JIRA and process mapping. Scan inside.")
ba("2026-12-25", "Service →|product company", "Moving from a service company to a product company?",
   "Service → product company", ["Worked on client project for a US bank", "Followed client requirements", "Delivered on time"],
   ["Built a payments feature used by 2 lakh users", "Cut page load time by 40% with caching", "Owned releases end to end for 3 modules"], 46, 80,
   ["Service resumes talk about clients and delivery.", "Product companies want to know what you built and what changed because of it."],
   ["Name the feature.", "Give the users or the speed improvement.", "Show ownership."],
   "Product companies want ownership and impact, not 'worked on client project'.")

# ---------------- Sat 26 Dec ----------------
myth("2026-12-26", "One resume for|every job?", "Sending the same resume to every job? That's the problem.",
     "One resume works for every job", "Each job uses different keywords",
     "tweak your summary and skills for each job",
     ["It saves time to send one resume everywhere.", "But every job description uses its own words."],
     ["The software scores your resume against that one job.", "A small tweak to your summary and skills can change the match a lot."],
     "The software scores you against each job separately. Ten minutes of tailoring can change the result.")
six("2026-12-26", "Check your|contact line", "One small mistake at the top can cost you the call.",
    "Contact line mistakes", ["name"], ["name"],
    "Start the clock. The scan begins at the very top.",
    "Your name and contact details are the first thing they read.",
    ["An old phone number or a casual email address looks careless.", "And a full home address takes space you don't need."],
    ["Use a professional email, your current number, city and your LinkedIn link.", "That's all the top line needs."],
     "Check your contact line: professional email, current number, city, LinkedIn. Nothing more.")
scan("2026-12-26", "Digital marketing", "Digital marketer?|Scan this", "Digital marketers, your resume might be missing the tools recruiters search for.",
     ["Social media", "Content", "Campaigns"], ["SEO", "Google Ads", "Google Analytics"], 50, 84,
     ["Marketing job posts usually name the exact tools.",
      "If you've run ads or tracked results, write the tool name and the numbers."],
     "Marketing resumes need tool names and results: SEO, Google Ads, Analytics.")
ba("2026-12-26", "Back after|a break", "Returning to work after a break? Fix this first.",
   "Returning after a break", ["Career break 2023-2025", "Previous: HR executive", "Looking for opportunities"],
   ["2023-2025: Career break (family); completed HR analytics course", "HR executive, 4 years: hiring for 200+ roles",
    "Updated: HRMS tools, LinkedIn Recruiter"], 40, 76,
   ["The break is listed, but nothing shows you're ready to return.", "And the old experience has no detail."],
   ["Say what you did during the break, even briefly.", "Bring back the numbers from your old role.", "Show you're current with today's tools."],
   "Coming back after a career break? Show you're current, and bring back your numbers.")

if __name__ == "__main__":
    json.dump(R, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "reels.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(R), "reels")
