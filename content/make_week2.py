"""Weeks 2-3 (27 Dec 2026 - 4 Jan 2027) Reel scripts. Run this to rebuild content/reels.json with week 1 and these.
Same four daily designs and slots as week 1."""
import json, os
from make_week1 import R, myth, six, scan, ba

# ---------------- Sun 27 Dec ----------------
myth("2026-12-27", "Fancy design?|Keep it plain", "A fancy resume design can cost you the interview.",
     "Icons and graphics make a resume stand out", "Plain text is read most reliably",
     "plain font, standard headings, no graphics",
     ["Icons, text boxes and graphics look creative to a person.", "Many ATS skip or scramble anything that is not plain text."],
     ["A phone icon can make your number disappear.", "A text box can push your whole skills list out of order."],
     "Icons, text boxes and graphics can confuse resume software. A plain, clean layout is read most reliably.")
six("2026-12-27", "Short bullets|win", "Recruiters don't read long paragraphs. They skim.",
    "Short bullets", ["numbers", "titles"], ["summary"],
    "Start the clock. A recruiter is skimming your job history.",
    "Short bullets with a number in them are the part that gets noticed.",
    ["A five-line paragraph under a job is usually skipped.", "Long blocks of text hide your best achievements."],
    ["Keep each bullet to one or two lines.", "Start with what you did, and end with the result."],
    "Keep bullets to one or two lines, and put a number in them. Long paragraphs get skipped.")
scan("2026-12-27", "Digital marketer", "Digital marketer?|Scan this", "Digital marketers, your resume may be missing the exact tools recruiters search for.",
     ["SEO", "Social media", "Content"], ["Google Analytics", "Google Ads", "Campaign ROI"], 48, 82,
     ["Job posts name the tools: Google Analytics and Google Ads, not just 'digital marketing'.",
      "Add the tool, what you did with it, and one result you can prove."],
     "Digital marketing resumes often miss Google Analytics, Google Ads and campaign ROI. If you've used them, name them.")
ba("2026-12-27", "Summary that|says something", "Your resume summary probably says nothing.",
   "Resume summary", ["Dynamic professional with good skills", "Looking for a growth-oriented company", "Hard working and team player"],
   ["Accounts executive, 5 years in GST filing and reconciliation", "Handled 300+ vendor accounts in Tally and Excel",
    "Looking for a senior accounts role in manufacturing"], 41, 79,
   ["Dynamic, growth-oriented, team player.", "There is no role, no skill and no experience in it."],
   ["Say who you are in one line: role, years, and your main tools.", "Then say what you want next."],
   "Replace the buzzwords in your summary with your role, your years of experience and your main tools.")

# ---------------- Mon 28 Dec ----------------
myth("2026-12-28", "Contact in header?|Risky", "Putting your phone number in the header could hide it.",
     "Header and footer are the best place for contact details", "Some ATS ignore headers and footers",
     "put your contact details in the main body",
     ["Many resume templates place your name and phone number in the page header.", "It looks tidy."],
     ["But some systems don't read headers and footers at all.", "A recruiter can end up with a resume that has no way to reach you."],
     "Some ATS skip headers and footers. Put your name, phone and email in the main body of the page.")
six("2026-12-28", "Experienced?|Education goes down", "You have ten years of experience. Why does your resume start with your degree?",
    "Where education goes", ["titles", "companies"], ["education"],
    "Watch the clock. A recruiter is scanning from the top.",
    "With experience, they look for your recent job titles and companies first.",
    ["Your college marks from years ago are not what they came for.", "Putting education first pushes your best work down the page."],
    ["After a few years of work, move education below your experience.", "Keep it to the degree, the college and the year."],
    "If you have work experience, put it before education. Recruiters look for recent roles first.")
scan("2026-12-28", "HR executive", "HR executive?|Check these", "HR professionals, are you describing your work in words recruiters search for?",
     ["Recruitment", "Onboarding", "Employee relations"], ["ATS tools", "HRIS", "Payroll processing"], 50, 83,
     ["Hiring managers search for tools like HRIS and payroll software by name.", "If you've used one, name it and say how you used it."],
     "HR resumes often leave out HRIS, ATS tools and payroll. Name the systems you have actually used.")
ba("2026-12-28", "Project bullets|that work", "Your project descriptions are probably too vague.",
   "Project description", ["Worked on a project for the company", "Involved in testing and delivery", "Learned many new things"],
   ["Built a customer feedback form in Power Apps used by 120 staff", "Tested 40 features and logged 85 bugs in Jira",
    "Delivered 2 weeks before the deadline"], 44, 80,
   ["Worked on a project. Involved in testing.", "Which project? Which tools? What came out of it?"],
   ["Name the tool, the size and the result.", "Even a small project looks strong with one real number."],
   "A project line should name the tool, the scale and the result. Here's a before and after.")

# ---------------- Tue 29 Dec ----------------
myth("2026-12-29", "One resume|for all jobs?", "Sending the same resume to every job is costing you callbacks.",
     "One resume works for every job", "Each job post needs its own keywords",
     "match the top third to each job post",
     ["It saves time to send one resume everywhere.", "But each job post has its own exact words for the skills it wants."],
     ["The system looks for those words, not close cousins of them.", "A small edit to your top third can lift your match a lot."],
     "Different job posts ask for different words. Spend ten minutes matching your top third to each job.")
six("2026-12-29", "Company names|matter", "Recruiters notice which companies you worked at before they read a word of your work.",
    "Company names and dates", ["companies", "dates"], ["skills"],
    "Start the clock. This is the quick first look at your job history.",
    "The company name and the dates tell them where you've been and for how long.",
    ["If a company is little known, they can't judge it.", "Your skills list won't help them here."],
    ["Add a few words after a lesser-known company: what it does and its size.", "Use the same date format everywhere."],
    "Add a short line about lesser-known employers. Recruiters read companies and dates first.")
scan("2026-12-29", "Customer support executive", "Customer support?|Check this", "Customer support resumes often miss the words companies search for.",
     ["Customer service", "Email support", "Call handling"], ["CRM tools", "CSAT", "SLA"], 46, 81,
     ["Support job posts mention CRM tools, CSAT scores and SLAs by name.", "If you worked against targets, write the numbers."],
     "Customer support resumes should name CRM tools, CSAT and SLA targets. Add yours with real numbers.")
ba("2026-12-29", "Skills section|fix", "Your skills section might be hurting you.",
   "Skills section", ["MS Office, Internet, Typing", "Communication, teamwork, leadership", "Quick learner"],
   ["Excel (pivot tables, VLOOKUP), Tally ERP, GST filing", "SQL (joins, queries), Power BI dashboards", "Email and stakeholder reporting"], 39, 78,
   ["The list is broad, so the software finds nothing specific.", "Words like 'quick learner' are not skills it can match."],
   ["List specific tools and what you do with them.", "Group them so they are easy to scan."],
   "Swap vague skills for specific tools. Here's what a stronger skills section looks like.")

# ---------------- Wed 30 Dec ----------------
myth("2026-12-30", "Skill rating bars?|Delete them", "Those skill rating bars on your resume say nothing to the software.",
     "Rating bars and stars show my skill level", "Software can't read bars or stars",
     "list skills as plain words",
     ["Bars, stars and dots look good on a template.", "But they are shapes, not words."],
     ["The software reads the skill name and ignores the bar.", "A recruiter can't tell what four stars means either."],
     "Skill bars and stars are not read by resume software. List skills as words and show the level in your experience.")
six("2026-12-30", "Dates look|messy?", "Messy dates make recruiters stop trusting your resume.",
    "Date format", ["dates", "titles"], ["summary"],
    "Watch the clock. A recruiter is checking your timeline.",
    "They read your dates from the most recent role backwards.",
    ["If one job says 2021 and the next says March 21, it looks careless.", "Missing months make it hard to see your experience."],
    ["Pick one format and use it everywhere, like Mar 2021 to Aug 2023.", "Put your most recent role first."],
    "Use one date format throughout, and list your latest job first. A clean timeline builds trust.")
scan("2026-12-30", "Accountant", "Accountant?|Scan this", "Accountants, your resume might be missing the software names companies ask for.",
     ["Bookkeeping", "Reconciliation", "Tally"], ["GST filing", "TDS", "MIS reporting"], 53, 85,
     ["Job posts for accountants in India often ask for GST, TDS and MIS reporting by name.", "If you handled them, say it in those words."],
     "Accounting resumes should name GST, TDS and MIS reporting if you've handled them.")
ba("2026-12-30", "Intern resume|makeover", "An internship line that says nothing won't help you.",
   "Internship experience", ["Intern at XYZ Company", "Learned about marketing", "Helped the team"],
   ["Marketing intern, 3 months: wrote 20 posts, grew page reach by 18 percent", "Used Canva and Google Sheets to track campaigns",
    "Presented results to the founder"], 36, 77,
   ["Intern. Learned. Helped.", "No tool, no task, no result."],
   ["Say what you made or did, which tool you used, and what changed.", "Short internships are fine when the work is clear."],
   "Make internships count: name the work, the tool and one result.")

# ---------------- Thu 31 Dec ----------------
myth("2026-12-31", "Longer resume|is better?", "A longer resume doesn't mean a stronger one.",
     "A longer resume looks more experienced", "Short and relevant gets read",
     "one page early on, two pages at most",
     ["It feels like more pages show more effort.", "But a recruiter has dozens of resumes to get through."],
     ["Early in your career, one page is usually enough.", "Even with long experience, two pages is a sensible limit."],
     "Early in your career, keep it to one page. With long experience, two pages is plenty.")
six("2026-12-31", "Your name|and headline", "The very first thing a recruiter reads is your name and your headline.",
    "Name and headline", ["name", "titles"], ["education"],
    "Start the clock. The scan begins at the top of the page.",
    "Your name, and a headline with the role you want, tell them who you are.",
    ["If the top says only 'Resume' or 'CV', that space is wasted.", "A college name at the top says little for an experienced person."],
    ["Put your name, then the role you're targeting, like Senior Accountant.", "Keep your phone and email on the same line."],
    "Use the top of your resume for your name and the role you want. It's the first thing they read.")
scan("2026-12-31", "Sales executive", "Sales executive?|Check this", "Sales resumes often hide the numbers that matter most.",
     ["Lead generation", "Client meetings", "Negotiation"], ["CRM", "Quota achievement", "B2B sales"], 49, 84,
     ["Sales roles search for CRM tools and targets, not just 'good with people'.", "Write the target and what you achieved against it."],
     "Sales resumes need targets and results. Add CRM tools, quota achievement and B2B or B2C in your own words.")
ba("2026-12-31", "Achievements|not duties", "Your resume lists your duties. It should list your wins.",
   "Duties to achievements", ["Responsible for sales in my region", "Handled customer meetings", "Prepared monthly reports"],
   ["Grew regional sales by 22 percent in 12 months", "Closed 14 new B2B clients, average deal 3 lakh",
    "Cut report time from 2 days to 3 hours with a Power BI dashboard"], 42, 82,
   ["Every line describes the job, not the person.", "Anyone in the same role could write the same thing."],
   ["Turn each duty into a result with a number.", "If you don't have exact numbers, use honest estimates."],
   "Turn duties into achievements: what you did, and what changed because of it.")

# ---------------- Fri 1 Jan ----------------
myth("2027-01-01", "Creative headings?|Not now", "Creative section names can make your resume harder to read.",
     "Unique section names show personality", "Standard headings are understood best",
     "use Experience, Education, Skills",
     ["Names like 'My Journey' or 'What I Bring' feel fresh.", "But resume software looks for the usual section names."],
     ["If it can't find Experience, it may not read your jobs as jobs.", "Your best work can end up unsorted."],
     "Use standard section names like Experience, Education and Skills. Save the personality for your bullets.")
six("2027-01-01", "Recent role first|always", "Start the new year with your resume in the right order.",
    "Latest role first", ["titles", "dates"], ["education"],
    "Watch the clock. A recruiter is reading your history.",
    "They want your most recent job at the top, with its dates.",
    ["Older roles first make them dig for your current level.", "That wastes the few seconds you have."],
    ["List your jobs from newest to oldest.", "Give the latest role the most detail."],
    "List your jobs newest first, and give the latest the most detail. Recruiters care about recent work.")
scan("2027-01-01", "Project manager", "Project manager?|Scan this", "Project managers, the right keywords can open the next door.",
     ["Project planning", "Stakeholder management", "Team leadership"], ["Agile", "Risk management", "Budget tracking"], 51, 85,
     ["Job posts name the method: Agile, Scrum or Waterfall.", "Add the size of your team and your budget if you can."],
     "Project manager resumes should name the method, tools, team size and budget. Add what you've really handled.")
ba("2027-01-01", "Job titles|made clear", "A confusing job title can make a good resume look weak.",
   "Job titles", ["Associate Level 2", "Executive 3", "Team Member"],
   ["Customer Support Executive (Associate Level 2)", "Business Analyst (Executive 3)", "Software Tester (Team Member)"], 45, 80,
   ["Internal titles mean nothing outside your company.", "The software searches for the usual market titles."],
   ["Use the common title and keep the official one in brackets.", "It's honest and easy to find."],
   "Add the market-standard title next to your internal one, so both people and software understand it.")

# ---------------- Sat 2 Jan ----------------
myth("2027-01-02", "ATS rejects you?|Not quite", "Most people believe the ATS rejects them automatically. That's not the full story.",
     "The ATS automatically rejects most resumes", "Recruiters search and filter what the ATS holds",
     "make your resume easy to find and read",
     ["An ATS stores and sorts the resumes a company receives.", "It is mainly a database."],
     ["Recruiters search it by keywords, titles and skills.", "If your resume doesn't use those words, it simply isn't found."],
     "Most ATS organise resumes, and recruiters search them. Use the right words so you can be found.")
six("2027-01-02", "Numbers get|noticed", "Numbers are the fastest way to get a recruiter's attention.",
    "Numbers and companies", ["numbers", "companies"], ["summary"],
    "Start the clock. A recruiter is skimming for proof.",
    "Numbers jump out: a percentage, a count, a time saved.",
    ["A page without a single number looks like a list of duties.", "A summary full of adjectives doesn't prove anything."],
    ["Add one number to each of your top bullets.", "Revenue, time, team size, users, tickets. Anything real."],
    "Put a real number in your top bullets. Numbers are what recruiters notice first.")
scan("2027-01-02", "Software tester", "Software tester?|Scan this", "Testers, your resume may be missing the tools recruiters search for.",
     ["Manual testing", "Test cases", "Bug reporting"], ["Selenium", "API testing", "Jira"], 47, 82,
     ["Tester job posts often name Selenium, Postman and Jira.", "If you have used them, write which tool you used for what."],
     "Tester resumes should name Selenium, API testing and Jira if you've worked with them.")
ba("2027-01-02", "Resume headline|upgrade", "A weak headline at the top wastes your best space.",
   "Resume headline", ["Resume", "Curriculum Vitae", "Fresher looking for a job"],
   ["Priya Sharma | Business Analyst | SQL, Power BI, Excel", "Hyderabad | priya@email.com | 98xxxxxx10", "Targeting: Business Analyst roles"], 40, 78,
   ["The top of the page has no name, no role and no skills.", "That's the most-read space on your resume."],
   ["Lead with your name and the role you want.", "Add two or three key skills beside it."],
   "Use your headline for your name, your target role and your top skills.")

# ---------------- Sun 3 Jan ----------------
myth("2027-01-03", "Add a photo?|Skip it", "Putting a photo on your resume can cause problems.",
     "A photo makes a resume personal", "Photos can break parsing and are unnecessary",
     "skip the photo, add your LinkedIn link",
     ["It's common to see photos on resumes in India.", "But resume software can't use them."],
     ["A photo placed in the header can disturb how your text is read.", "Many recruiters prefer to focus on skills."],
     "Skip the photo. It can disturb how resume software reads your page, and it adds nothing to your skills.")
six("2027-01-03", "Skills near|the top", "Recruiters look for your skills near the top.",
    "Skills to match the job", ["skills", "titles"], ["summary"],
    "Watch the clock. A recruiter has the job post open next to your resume.",
    "They compare the skills in the post with the skills they can see on your page.",
    ["If your skills are buried on page two, they may not find them.", "A summary about being passionate doesn't help the match."],
    ["Put a skills section near the top, in the job's own words.", "Only list skills you can talk about in an interview."],
    "Show your key skills near the top, in the words the job post uses. Make the match easy to see.")
scan("2027-01-03", "Content writer", "Content writer?|Scan this", "Content writers, a few keywords can decide if you're shortlisted.",
     ["Blog writing", "Copywriting", "Editing"], ["SEO writing", "WordPress", "Keyword research"], 50, 84,
     ["Content jobs ask for SEO and a CMS like WordPress by name.", "Add links or numbers: articles written, traffic gained."],
     "Content writer resumes often miss SEO writing, WordPress and keyword research. Add them if you've done the work.")
ba("2027-01-03", "Fresher education|focus", "As a fresher, how you show your education matters.",
   "Fresher education section", ["B.Tech, 2025, 7.8 CGPA", "Class 12, Class 10 marks", "Hobbies: music, travel"],
   ["B.Tech Computer Science, 2025", "Projects: weather app in Python, student database in SQL", "Certification: Excel and SQL course"], 37, 77,
   ["The education is there, but it's all about marks.", "Nothing shows what you can do."],
   ["Add projects, tools and certifications beside your degree.", "Hobbies can go, unless they relate to the job."],
   "Freshers: show projects and tools next to your degree, not only marks.")

# ---------------- Mon 4 Jan ----------------
myth("2027-01-04", "Hidden keywords?|Don't", "Hiding keywords in white text is a trick that often backfires.",
     "White text keywords beat the system", "Hidden text can get you rejected",
     "use keywords honestly, in your real experience",
     ["Some people paste job words in white font, hoping the software counts them.", "It can look clever."],
     ["Many systems and recruiters spot hidden text, and it can get you rejected.", "It also tells a recruiter nothing true about you."],
     "Don't hide keywords in white text. Use the right words honestly in your real experience instead.")
six("2027-01-04", "Do your bullets|show proof?", "Recruiters read your bullets for proof, not for adjectives.",
    "Proof in bullets", ["numbers", "companies"], ["summary"],
    "Start the clock. A recruiter is reading your latest job.",
    "They stop at bullets that show a result with a number.",
    ["Words like hardworking and dedicated don't prove anything.", "A summary built from adjectives gets skipped."],
    ["Write what you did and what changed.", "Keep the best proof in your most recent role."],
    "Show proof, not adjectives. Put results and numbers in your latest role first.")
scan("2027-01-04", "Operations executive", "Operations role?|Check this", "Operations resumes often miss the process words that recruiters search for.",
     ["Vendor coordination", "Inventory", "Reporting"], ["Process improvement", "ERP", "Cost reduction"], 48, 83,
     ["Operations job posts mention ERP, MIS and process improvement.", "If you saved time or cost, write the number."],
     "Operations resumes should name ERP tools, process improvement and cost savings, with real numbers.")
ba("2027-01-04", "Career switch|resume", "Changing careers? Your old resume won't carry you.",
   "Career switch", ["Teacher with 6 years of experience", "Good at explaining and communicating", "Looking to move to corporate"],
   ["Teacher turned learning content developer: built 40 lessons and quizzes in PowerPoint and Canva", "Trained 300+ students, 92 percent pass rate",
    "Course: Instructional design, 2025"], 33, 76,
   ["The old resume talks about teaching only.", "It doesn't match any corporate job post."],
   ["Describe past work using the new role's words.", "Show a course, a project or a sample that proves the switch."],
   "Switching careers? Describe your past work in the new role's words, and show proof.")

if __name__ == "__main__":
    json.dump(R, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "reels.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(R), "reels")
