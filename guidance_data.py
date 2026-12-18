# ==========================================
# GUIDANCE DATA (NEW)
# ------------------------------------------
# Plain Python dictionaries and lists only.
# Nothing here changes the original logic;
# app.py just imports and uses this data.
#
# Contains:
#   1. STREAMS          -> info about each stream after 10th
#   2. EXTRA_INTERESTS  -> new interest options
#   3. EXTRA_COURSES    -> new courses (same format as COURSES)
#   4. ACTIVITIES       -> hobbies/activities and what they reveal
#   5. ROADMAPS         -> step-by-step path for every course
# ==========================================


# ------------------------------------------
# 1. STREAM INFORMATION (after Class 10)
# ------------------------------------------

STREAMS = {
    "🔬 Science (PCM)": {
        "overview": (
            "Physics, Chemistry and Mathematics. The main route to "
            "engineering, technology, architecture and pure sciences."
        ),
        "subjects": "Physics, Chemistry, Mathematics, English + one optional "
                    "(Computer Science / Physical Education etc.)",
        "exams": "JEE Main, JEE Advanced, state CETs (e.g. MHT-CET), "
                 "BITSAT, NATA, NDA",
        "careers": "Software Developer, Engineer, Data Scientist, Architect, "
                   "Scientist, Defence Officer, Pilot",
        "suits": "You enjoy maths, logic, building things and solving "
                 "problems step by step.",
    },
    "🧬 Science (PCB)": {
        "overview": (
            "Physics, Chemistry and Biology. The main route to medicine, "
            "life sciences and healthcare."
        ),
        "subjects": "Physics, Chemistry, Biology, English + one optional",
        "exams": "NEET-UG (medical courses), CUET-UG, IISER Aptitude Test, "
                 "university entrance tests",
        "careers": "Doctor, Dentist, Pharmacist, Nurse, Biotechnologist, "
                   "Researcher, Veterinarian, Physiotherapist",
        "suits": "You are curious about the human body, health, plants, "
                 "animals and how life works.",
    },
    "🧪 Science (PCMB)": {
        "overview": (
            "All four subjects together. It keeps both engineering and "
            "medical doors open, but the workload is heavy."
        ),
        "subjects": "Physics, Chemistry, Mathematics, Biology, English",
        "exams": "JEE, NEET, CUET-UG, state CETs",
        "careers": "Any career from PCM or PCB, plus Biomedical Engineering "
                   "and Bioinformatics",
        "suits": "You are unsure between engineering and medicine and can "
                 "handle a heavy study load.",
    },
    "📊 Commerce": {
        "overview": (
            "Business, money and economics. A strong base for finance, "
            "management and entrepreneurship."
        ),
        "subjects": "Accountancy, Business Studies, Economics, English "
                    "+ Maths (optional but very useful)",
        "exams": "CUET-UG, CA Foundation, CS Foundation, CMA Foundation, "
                 "IPMAT, SET and other college tests",
        "careers": "Chartered Accountant, Banker, Business Analyst, "
                   "Financial Planner, Manager, Entrepreneur",
        "suits": "You like numbers, business ideas, markets and how money "
                 "works.",
    },
    "🎨 Arts / Humanities": {
        "overview": (
            "People, society, language and creativity. Much wider than most "
            "students think, and it is not the 'easy' option."
        ),
        "subjects": "History, Political Science, Geography, Sociology, "
                    "Psychology, Economics, languages, Fine Arts, English",
        "exams": "CUET-UG, CLAT (law), UCEED / NID DAT (design), NATA "
                 "(architecture), UPSC / MPSC (civil services, after "
                 "graduation)",
        "careers": "Lawyer, Journalist, Psychologist, Designer, Teacher, "
                   "Civil Servant, Animator, Social Worker, Musician",
        "suits": "You enjoy reading, writing, debating, art, understanding "
                 "people and society.",
    },
    "🛠️ Diploma / Vocational (Polytechnic, ITI)": {
        "overview": (
            "Job-focused technical courses that start right after Class 10. "
            "You learn practical skills early."
        ),
        "subjects": "Trade or branch specific (e.g. Mechanical, Electrical, "
                    "Computer, Civil, Electrician, Fitter)",
        "exams": "Usually merit-based on Class 10 marks through the state "
                 "admission process (check your state's website)",
        "careers": "Technician, Junior Engineer, Supervisor, Skilled Trades. "
                   "A diploma can lead to B.Tech 2nd year (lateral entry).",
        "suits": "You prefer hands-on work, want to start earning earlier, or "
                 "want a lower-cost route into technical careers.",
    },
}


# ------------------------------------------
# 2. EXTRA INTEREST OPTIONS
# (added after the original 8 interests)
# ------------------------------------------

EXTRA_INTERESTS = [
    "Drawing & Art",
    "Writing",
    "Teaching",
    "Helping People",
    "Law & Society",
    "Music & Performing",
    "Sports & Fitness",
    "Cooking & Hospitality",
]


# ------------------------------------------
# 3. EXTRA COURSES
# Same format as the original COURSES list.
# Subjects must be one of: Mathematics, Physics,
# Chemistry, Biology, English, Social Science
# ------------------------------------------

EXTRA_COURSES = [
    {
        "name": "Architecture",
        "career": "Architect",
        "interests": ["Design", "Drawing & Art", "Problem Solving"],
        "subjects": ["Mathematics", "English"],
        "description": (
            "Design buildings and spaces by combining drawing, creativity "
            "and basic engineering."
        )
    },
    {
        "name": "Animation, VFX & Fine Arts",
        "career": "Animator / Illustrator / Graphic Designer",
        "interests": ["Drawing & Art", "Creativity", "Design"],
        "subjects": ["English", "Social Science"],
        "description": (
            "Create characters, visuals and stories for films, games, "
            "advertising and digital media."
        )
    },
    {
        "name": "Journalism & Mass Communication",
        "career": "Journalist / Content Creator",
        "interests": ["Writing", "Creativity"],
        "subjects": ["English", "Social Science"],
        "description": (
            "Learn reporting, writing, media production and how to "
            "communicate with the public."
        )
    },
    {
        "name": "Law (BA LLB / BBA LLB)",
        "career": "Lawyer / Legal Advisor",
        "interests": ["Law & Society", "Writing", "Problem Solving"],
        "subjects": ["English", "Social Science"],
        "description": (
            "Study the legal system, argue cases and help people and "
            "businesses with their legal needs."
        )
    },
    {
        "name": "Commerce & Chartered Accountancy",
        "career": "Chartered Accountant",
        "interests": ["Business", "Problem Solving"],
        "subjects": ["Mathematics", "English"],
        "description": (
            "Master accounting, taxation and auditing to manage the "
            "finances of people and companies."
        )
    },
    {
        "name": "MBBS / Medicine",
        "career": "Doctor",
        "interests": ["Healthcare", "Helping People", "Research"],
        "subjects": ["Biology", "Chemistry"],
        "description": (
            "Study the human body and diseases to diagnose and treat "
            "patients."
        )
    },
    {
        "name": "Education & Teaching",
        "career": "Teacher / Educator",
        "interests": ["Teaching", "Helping People"],
        "subjects": ["English", "Social Science"],
        "description": (
            "Learn how to teach, explain ideas simply and shape the next "
            "generation of students."
        )
    },
    {
        "name": "Psychology",
        "career": "Psychologist / Counsellor",
        "interests": ["Helping People", "Research", "Healthcare"],
        "subjects": ["English", "Social Science"],
        "description": (
            "Understand how people think, feel and behave, and help them "
            "with mental well-being."
        )
    },
    {
        "name": "Hotel Management & Culinary Arts",
        "career": "Chef / Hotel Manager",
        "interests": ["Cooking & Hospitality", "Business", "Creativity"],
        "subjects": ["English", "Mathematics"],
        "description": (
            "Learn food production, guest service and how to run hotels "
            "and restaurants."
        )
    },
    {
        "name": "Sports Science & Physical Education",
        "career": "Sports Coach / Fitness Trainer",
        "interests": ["Sports & Fitness", "Teaching"],
        "subjects": ["Biology", "English"],
        "description": (
            "Study fitness, training methods and coaching to work in "
            "sports and health."
        )
    },
    {
        "name": "Music & Performing Arts",
        "career": "Musician / Performer / Music Producer",
        "interests": ["Music & Performing", "Creativity"],
        "subjects": ["English", "Social Science"],
        "description": (
            "Train in music, dance or theatre and build a career in "
            "performance, teaching or production."
        )
    },
    {
        "name": "Social Work & Civil Services",
        "career": "Civil Servant / Social Worker / Policy Analyst",
        "interests": ["Helping People", "Law & Society", "Research"],
        "subjects": ["English", "Social Science"],
        "description": (
            "Understand society, government and public problems to work "
            "in administration or community development."
        )
    },
]


# ------------------------------------------
# 4. HOBBIES & ACTIVITIES
# For students who have NO formal knowledge of a
# field but have taken part in something related.
# "interests" are added silently to the student's
# interests so the recommender can use them.
# ------------------------------------------

ACTIVITIES = {
    "🎨 Drawing / painting / sketching": {
        "interests": ["Drawing & Art", "Creativity", "Design"],
        "insight": (
            "Drawing builds observation, imagination and visual thinking. "
            "You do not need any art background. These skills can be "
            "trained, and many designers and architects started with "
            "simple doodles."
        ),
        "fields": [
            ("Architecture", "Design buildings and spaces (needs drawing "
                             "plus maths)."),
            ("Animation & VFX", "Bring characters and scenes to life for "
                                "films and games."),
            ("UI/UX Design", "Design how apps and websites look and feel."),
            ("Fine Arts / Illustration", "Painting, comics, book and "
                                         "digital illustration."),
            ("Fashion & Product Design", "Design clothes or everyday "
                                         "products (NIFT / NID)."),
        ],
    },
    "✍️ Writing stories / blogs / poems": {
        "interests": ["Writing", "Creativity"],
        "insight": (
            "Writing shows that you can organise ideas and express them "
            "clearly. This is useful in many careers, not just literature."
        ),
        "fields": [
            ("Journalism & Mass Communication", "Report news and tell "
                                                "stories in media."),
            ("Law", "Strong writing and argument skills are a big "
                    "advantage."),
            ("Content & Publishing", "Write for websites, brands and "
                                     "books."),
            ("Education", "Explain ideas clearly as a teacher or "
                          "content creator."),
        ],
    },
    "🎤 Debates / public speaking / quizzes": {
        "interests": ["Law & Society", "Writing", "Teaching"],
        "insight": (
            "Speaking confidently and thinking on your feet are rare and "
            "valuable skills. They fit careers that involve persuading "
            "and explaining."
        ),
        "fields": [
            ("Law", "Argue cases and present evidence."),
            ("Civil Services", "Understand society and make decisions "
                               "for the public."),
            ("Journalism", "Interview people, anchor and report."),
            ("Teaching", "Explain ideas to a class."),
        ],
    },
    "🎵 Singing / dancing / playing an instrument": {
        "interests": ["Music & Performing", "Creativity"],
        "insight": (
            "Performing arts need practice, discipline and confidence. If "
            "you enjoy it, you can go beyond a hobby."
        ),
        "fields": [
            ("Music & Performing Arts", "Train as a performer, composer "
                                        "or teacher."),
            ("Sound Engineering & Music Production", "Record and mix "
                                                     "music digitally."),
            ("Event & Media", "Work in shows, films and entertainment."),
        ],
    },
    "⚽ Sports / athletics / fitness": {
        "interests": ["Sports & Fitness"],
        "insight": (
            "Sports teach teamwork, discipline and handling pressure. "
            "There are careers beyond being a player."
        ),
        "fields": [
            ("Sports Science & Physical Education", "Coaching, fitness "
                                                    "training and sports "
                                                    "management."),
            ("Physiotherapy", "Help athletes and patients recover "
                              "(health-science route)."),
            ("Sports Analytics & Media", "Study performance data or "
                                         "commentate and report."),
        ],
    },
    "🔬 Science fair / experiments / curiosity": {
        "interests": ["Research", "Problem Solving"],
        "insight": (
            "Asking why and how things work is the heart of science. "
            "Experiments show you enjoy testing ideas."
        ),
        "fields": [
            ("Biotechnology / Biomedical Science", "Research in biology "
                                                   "and health."),
            ("Pure Sciences", "Physics, Chemistry or Maths research."),
            ("AI & Data Science", "Find patterns in data."),
            ("Medicine", "Apply science to treat people."),
        ],
    },
    "💻 Coding / making apps / gaming": {
        "interests": ["Programming", "Problem Solving"],
        "insight": (
            "If you like building or understanding games and apps, "
            "programming and logic are likely strengths."
        ),
        "fields": [
            ("Computer Science Engineering", "Build software and "
                                             "systems."),
            ("AI & Data Science", "Teach computers to learn from data."),
            ("UI/UX & Game Design", "Design the look and feel of apps "
                                    "and games."),
        ],
    },
    "🔧 Fixing gadgets / circuits / robotics club": {
        "interests": ["Electronics", "Problem Solving"],
        "insight": (
            "Opening things up to see how they work is a classic sign of "
            "an engineering mindset."
        ),
        "fields": [
            ("Electronics & Robotics", "Build smart machines and "
                                       "sensors."),
            ("Mechanical Engineering", "Design machines and vehicles."),
            ("Diploma / ITI routes", "Start hands-on technical work "
                                     "earlier."),
        ],
    },
    "🤝 Volunteering / NSS / helping others": {
        "interests": ["Helping People"],
        "insight": (
            "Caring about others and community problems points to "
            "careers focused on service and support."
        ),
        "fields": [
            ("Social Work & Civil Services", "Work on public and "
                                             "community problems."),
            ("Psychology & Counselling", "Support people's mental "
                                         "well-being."),
            ("Medicine & Healthcare", "Treat and care for patients."),
            ("Teaching", "Guide and support students."),
        ],
    },
    "🧑‍🏫 Teaching friends / juniors": {
        "interests": ["Teaching", "Helping People"],
        "insight": (
            "If friends come to you to understand a topic, you may have "
            "a natural gift for explaining."
        ),
        "fields": [
            ("Education & Teaching", "Become a school teacher or "
                                     "educator."),
            ("Ed-tech & Content Creation", "Create learning videos and "
                                           "courses."),
            ("Psychology", "Understand how people learn and think."),
        ],
    },
    "🍳 Cooking / baking": {
        "interests": ["Cooking & Hospitality", "Creativity"],
        "insight": (
            "Cooking mixes creativity, precision and care for others. "
            "It can become a real career."
        ),
        "fields": [
            ("Hotel Management & Culinary Arts", "Train as a chef or "
                                                 "hotel manager."),
            ("Food Technology & Nutrition", "Work on food products and "
                                            "healthy eating."),
            ("Food Business", "Start a cafe, bakery or cloud kitchen."),
        ],
    },
    "🛍️ Running a stall / selling / organising events": {
        "interests": ["Business"],
        "insight": (
            "Selling, planning and organising show leadership and a "
            "sense for what people want."
        ),
        "fields": [
            ("Commerce & Chartered Accountancy", "Handle money and "
                                                 "finance."),
            ("Business Analytics / BBA", "Use data and management skills "
                                         "to run businesses."),
            ("Entrepreneurship & Event Management", "Start and manage "
                                                    "your own ventures."),
        ],
    },
    "📸 Photography / video editing / reels": {
        "interests": ["Creativity", "Design"],
        "insight": (
            "Framing, colour and storytelling are real visual skills used "
            "across media and design careers."
        ),
        "fields": [
            ("Journalism & Mass Communication", "Photojournalism, video "
                                                "and media production."),
            ("Animation & VFX", "Visual effects and editing for films "
                                "and games."),
            ("UI/UX & Graphic Design", "Visual design for brands and "
                                       "apps."),
        ],
    },
}


# ------------------------------------------
# 5. CAREER ROADMAPS
# One roadmap per course name (same name as in COURSES).
# Keys used by guidance_ui.show_roadmaps()
# ------------------------------------------

ROADMAP_STEPS = [
    ("start_now",   "🌱 Start right now (Class 10)"),
    ("class_11_12", "📘 Class 11 - 12"),
    ("exams",       "📝 Entrance exams / admission"),
    ("college",     "🎓 College / degree"),
    ("skills",      "🛠️ Skills to build alongside"),
    ("jobs",        "💼 Jobs and growth"),
]

ROADMAPS = {

    # ---------- ORIGINAL COURSES ----------

    "Computer Science Engineering": {
        "stream": "Science (PCM). Computer Science as an optional subject "
                  "is a bonus.",
        "start_now": "Learn basic Python or C with a free course (CS50, "
                     "freeCodeCamp or similar). Solve small logic puzzles "
                     "and build one tiny project, like a quiz game.",
        "class_11_12": "Take Physics, Chemistry and Maths. Maths matters "
                       "most, so build strong basics early.",
        "exams": "JEE Main (NITs, IIITs), JEE Advanced (IITs), state CETs "
                 "such as MHT-CET, plus private options like BITSAT and "
                 "VITEEE.",
        "college": "4-year B.E./B.Tech in Computer Science. Choose a "
                   "college for its learning culture and placements, not "
                   "only its name.",
        "skills": "One strong programming language, data structures and "
                  "algorithms, Git/GitHub, SQL and 2-3 real projects.",
        "jobs": "Software Developer, then Senior Engineer, Tech Lead or "
                "Architect. You can also do M.Tech/MS or start your own "
                "product.",
    },
    "Artificial Intelligence & Data Science": {
        "stream": "Science (PCM) with strong Maths.",
        "start_now": "Learn Python basics, play with simple data in Excel "
                     "or Google Sheets, and watch beginner videos on what "
                     "machine learning is.",
        "class_11_12": "PCM. Pay special attention to algebra, statistics "
                       "and probability.",
        "exams": "JEE Main / Advanced, state CETs (e.g. MHT-CET), BITSAT "
                 "and other private university tests.",
        "college": "B.Tech in AI & Data Science (or CSE, then specialise). "
                   "B.Sc in Data Science or Statistics is another route.",
        "skills": "Python, statistics, linear algebra basics, SQL, pandas "
                  "and scikit-learn, and practice projects on Kaggle.",
        "jobs": "Data Analyst, ML Engineer, Data Scientist, AI Engineer. "
                "Research roles usually need M.Tech/MS/PhD.",
    },
    "Electronics & Robotics": {
        "stream": "Science (PCM). A Diploma after Class 10 is also "
                  "possible.",
        "start_now": "Get an Arduino starter kit, make an LED blink, then "
                     "build a small sensor project. Join the school "
                     "science or robotics club.",
        "class_11_12": "PCM. Physics (electricity and magnetism) is "
                       "especially important.",
        "exams": "JEE Main / Advanced and state CETs (e.g. MHT-CET).",
        "college": "B.Tech in Electronics & Communication, Instrumentation "
                   "or Robotics & Automation. After a 3-year Diploma you "
                   "can join B.Tech 2nd year through lateral entry.",
        "skills": "Circuit basics, C/C++ and Python, microcontrollers "
                  "(Arduino, Raspberry Pi), sensors, PCB design basics.",
        "jobs": "Embedded Engineer, Robotics / Automation Engineer, IoT "
                "Developer, Electronics Design Engineer.",
    },
    "Mechanical Engineering": {
        "stream": "Science (PCM), or a Mechanical Diploma after Class 10.",
        "start_now": "Safely take apart an old toy or bicycle to see how "
                     "parts work. Try a free 3D tool like Tinkercad.",
        "class_11_12": "PCM with focus on Physics (mechanics) and Maths.",
        "exams": "JEE Main / Advanced and state CETs (e.g. MHT-CET).",
        "college": "4-year B.Tech/B.E. in Mechanical Engineering. A "
                   "Diploma plus lateral entry is an alternative.",
        "skills": "CAD (AutoCAD, SolidWorks), mechanics, manufacturing "
                  "basics and a little programming.",
        "jobs": "Design Engineer, Manufacturing / Production Engineer, "
                "Automotive Engineer. Government jobs via GATE and PSU "
                "exams.",
    },
    "UI/UX and Digital Design": {
        "stream": "Any stream works (Arts, Commerce or Science). Pick "
                  "subjects you enjoy.",
        "start_now": "Redesign one screen of your favourite app on paper, "
                     "then try Figma (free). Notice what makes apps easy "
                     "or confusing.",
        "class_11_12": "Any stream. English and basic computer skills "
                       "help. Keep sketching and collecting ideas.",
        "exams": "UCEED (B.Des at IITs and some institutes), NID DAT, and "
                 "the entrance tests of private design colleges (check "
                 "each one).",
        "college": "B.Des (4 years), B.Sc / BA in Design, or B.Tech / BCA "
                   "in Computer Science followed by design courses.",
        "skills": "Colour, layout and typography, Figma, user research, "
                  "basic HTML/CSS, and a portfolio of 3-5 case studies.",
        "jobs": "UI/UX Designer, Product Designer, UX Researcher, Design "
                "Lead.",
    },
    "Business Analytics": {
        "stream": "Commerce (with Maths) or Science (PCM).",
        "start_now": "Learn basic Excel or Google Sheets, make a simple "
                     "sales or budget chart, and read one business news "
                     "article a day.",
        "class_11_12": "Commerce with Maths, or PCM. Statistics and "
                       "Economics are helpful.",
        "exams": "CUET-UG for many universities, SET (Symbiosis), IPMAT "
                 "for integrated management at IIMs, and state-level "
                 "CETs where applicable (check current rules).",
        "college": "BBA, B.Com, B.Sc Statistics / Data Science, or "
                   "B.Tech in CSE / AI. An MBA or M.Sc in analytics can "
                   "follow.",
        "skills": "Excel, SQL, Power BI or Tableau, basic statistics, "
                  "Python and clear communication.",
        "jobs": "Business Analyst, Data Analyst, Consultant, "
                "Product / Operations Manager.",
    },
    "Biotechnology": {
        "stream": "Science (PCB, or PCMB for more options).",
        "start_now": "Read beginner articles on genetics and biotech, and "
                     "try a science-fair project involving plants, "
                     "microbes or food.",
        "class_11_12": "PCB with a strong base in Biology and Chemistry.",
        "exams": "CUET-UG and university tests (B.Sc), IISER Aptitude Test "
                 "(research-focused BS-MS), JEE Main / state CETs "
                 "(B.Tech Biotechnology).",
        "college": "B.Sc or B.Tech in Biotechnology, then M.Sc/M.Tech and "
                   "often a PhD for research careers.",
        "skills": "Lab techniques, genetics and microbiology basics, "
                  "simple data handling (Python or R), scientific "
                  "writing.",
        "jobs": "Research Associate / Scientist, Lab Scientist, Quality "
                "Analyst in pharma and biotech companies. Higher studies "
                "open many more options.",
    },
    "Biomedical Science": {
        "stream": "Science (PCB).",
        "start_now": "Learn how the body works from NCERT Biology or "
                     "reliable videos, and talk to a doctor or lab "
                     "technician about their work.",
        "class_11_12": "PCB with focus on Biology and Chemistry.",
        "exams": "CUET-UG and university or college entrance tests.",
        "college": "3-year B.Sc Biomedical Science, followed by M.Sc and "
                   "possibly a PhD or medical research roles.",
        "skills": "Biology, chemistry, lab skills, basic statistics and "
                  "careful record keeping.",
        "jobs": "Biomedical Scientist, Clinical Research Associate, "
                "Medical Lab Scientist, Research Assistant.",
    },

    # ---------- NEW COURSES ----------

    "Architecture": {
        "stream": "Science (PCM). Maths is required for B.Arch in most "
                  "colleges.",
        "start_now": "Sketch buildings and rooms around you. Learn basic "
                     "perspective drawing and notice how spaces feel.",
        "class_11_12": "PCM. Colleges usually ask for minimum marks in "
                       "PCM, so do not neglect it. Keep drawing.",
        "exams": "NATA (drawing and aptitude test) or JEE Main Paper 2 "
                 "(B.Arch).",
        "college": "5-year B.Arch. You must register with the Council of "
                   "Architecture to practise.",
        "skills": "Freehand sketching, 3D modelling (SketchUp, AutoCAD), "
                  "design thinking, basic structures.",
        "jobs": "Architect, Urban Planner, Interior or Landscape "
                "Designer, Conservation Architect.",
    },
    "Animation, VFX & Fine Arts": {
        "stream": "Any stream. Take Fine Arts or Computer subjects if your "
                  "school offers them.",
        "start_now": "Draw for 15-30 minutes every day. Try free tools "
                     "like Blender (3D) or Krita (digital painting), and "
                     "start saving your best work.",
        "class_11_12": "Any stream. Build a portfolio of your best "
                       "drawings and digital work.",
        "exams": "NID DAT, UCEED, CUET-UG (for some BFA programmes), or "
                 "the drawing / portfolio test of each college.",
        "college": "BFA, B.Des, or a B.Sc / BA in Animation, VFX and "
                   "Multimedia (3-4 years).",
        "skills": "Drawing and anatomy, colour, storytelling, Blender, "
                  "Photoshop / Krita, After Effects. A strong portfolio "
                  "matters more than marks.",
        "jobs": "Animator, Illustrator, VFX Artist, Game Artist, Graphic "
                "Designer, Storyboard Artist.",
    },
    "Journalism & Mass Communication": {
        "stream": "Any stream. Arts / Humanities is the most common.",
        "start_now": "Read a newspaper daily, write a short blog or school "
                     "magazine article, and practise summarising news in "
                     "your own words.",
        "class_11_12": "Any stream. Focus on English and Social Science "
                       "(Political Science, History).",
        "exams": "CUET-UG and college entrance tests such as SET "
                 "(Symbiosis). IIMC's own test is mainly for "
                 "postgraduate courses.",
        "college": "3-year BA / BJMC in Journalism and Mass "
                   "Communication, and a master's if you want to "
                   "specialise.",
        "skills": "Clear writing, reporting, video and audio editing, "
                  "social media and fact-checking.",
        "jobs": "Reporter, Content Writer, Editor, Video Producer, "
                "PR / Communication Specialist.",
    },
    "Law (BA LLB / BBA LLB)": {
        "stream": "Any stream. Law is open to all, and Arts is common.",
        "start_now": "Read a newspaper daily, follow student-friendly "
                     "explainers on court cases, and join debate or mock "
                     "court activities.",
        "class_11_12": "Any stream. Improve English, reading "
                       "comprehension and general knowledge.",
        "exams": "CLAT (National Law Universities), AILET (NLU Delhi), "
                 "SLAT (Symbiosis) and state law CETs such as "
                 "Maharashtra's 5-year LL.B. CET.",
        "college": "5-year integrated BA LLB / BBA LLB (or 3-year LLB "
                   "after graduation). Clear the AIBE (All India Bar "
                   "Examination) to practise.",
        "skills": "Reading and writing, logical reasoning, public "
                  "speaking and research.",
        "jobs": "Lawyer, Corporate Counsel, Legal Advisor, Judge (via "
                "judicial services exams), Legal Journalist.",
    },
    "Commerce & Chartered Accountancy": {
        "stream": "Commerce (Accountancy, Business Studies, Economics). "
                  "Maths is optional but useful.",
        "start_now": "Understand basics like profit, loss, tax and "
                     "interest. Try making a household budget in a "
                     "spreadsheet.",
        "class_11_12": "Commerce stream. You can register for CA "
                       "Foundation with ICAI after Class 10 and appear "
                       "after Class 12.",
        "exams": "CA Foundation, then Intermediate and Final (ICAI). "
                 "Related options: CS (ICSI), CMA (ICMAI), or B.Com plus "
                 "CUET-UG.",
        "college": "Many students do B.Com alongside CA. CA has three "
                   "levels plus practical training (articleship) under a "
                   "practising CA.",
        "skills": "Accounting, taxation basics, Excel, attention to "
                  "detail and patience for long study hours.",
        "jobs": "Chartered Accountant, Auditor, Tax Consultant, Finance "
                "Manager, or start your own practice.",
    },
    "MBBS / Medicine": {
        "stream": "Science (PCB). Biology and Chemistry are compulsory.",
        "start_now": "Build a strong NCERT Science base, follow reliable "
                     "health talks, and volunteer at a health camp if "
                     "possible.",
        "class_11_12": "PCB with strong NCERT Biology, Chemistry and "
                       "Physics. Start NEET preparation early.",
        "exams": "NEET-UG (national exam for MBBS, BDS and most medical "
                 "courses).",
        "college": "MBBS takes about 4.5 years plus 1 year compulsory "
                   "internship. Specialise later with a postgraduate "
                   "(MD/MS) entrance exam.",
        "skills": "Strong understanding of Biology, patience, empathy, "
                  "communication and handling stress.",
        "jobs": "Doctor, Specialist / Surgeon, Medical Researcher, Public "
                "Health Officer. Backup paths: BDS, BAMS, BHMS, "
                "physiotherapy, nursing, allied health, biotech.",
    },
    "Education & Teaching": {
        "stream": "Any stream. Choose subjects you would like to teach.",
        "start_now": "Teach a topic to a friend or junior and notice how "
                     "you can explain it more simply.",
        "class_11_12": "Any stream. Pick subjects you enjoy and could "
                       "teach one day.",
        "exams": "CUET-UG for BA/B.Sc, then B.Ed. Or the 4-year "
                 "Integrated Teacher Education Programme (ITEP) through "
                 "NCET.",
        "college": "Graduation plus 2-year B.Ed, or 4-year ITEP. M.Ed / "
                   "M.A / M.Sc later if you want to teach higher classes.",
        "skills": "Communication, patience, subject knowledge, simple "
                  "explanations, classroom handling and ed-tech tools.",
        "jobs": "School Teacher (clear CTET / state TET), Lecturer "
                "(Master's plus NET / SET), Education Counsellor, "
                "Ed-tech Content Creator.",
    },
    "Psychology": {
        "stream": "Any stream. Arts (with Psychology if offered) or "
                  "Science both work.",
        "start_now": "Read beginner books or articles on how the mind "
                     "works and practise listening to friends without "
                     "judging.",
        "class_11_12": "Any stream. English and Biology / Psychology "
                       "subjects help.",
        "exams": "CUET-UG and university entrance tests for BA / B.Sc "
                 "Psychology.",
        "college": "3-year BA / B.Sc Psychology, then an M.A / M.Sc "
                   "(needed for most counselling and clinical roles).",
        "skills": "Listening, empathy, research methods, basic "
                  "statistics and writing. Clinical practice needs an "
                  "RCI-recognised qualification.",
        "jobs": "Counsellor, School Psychologist, Clinical Psychologist "
                "(after an RCI-recognised course), HR / Organisational "
                "Psychologist, Researcher.",
    },
    "Hotel Management & Culinary Arts": {
        "stream": "Any stream. Commerce, Arts and Science all work.",
        "start_now": "Cook a simple meal at home, learn kitchen hygiene, "
                     "and notice how good restaurants treat customers.",
        "class_11_12": "Any stream. Focus on English and communication.",
        "exams": "NCHM JEE for the BSc in Hospitality and Hotel "
                 "Administration at government IHMs. Many private "
                 "colleges have their own tests.",
        "college": "3-4 year BSc / BHM in Hospitality, or a diploma in "
                   "Culinary Arts / Food Production.",
        "skills": "Cooking and service basics, communication, grooming, "
                  "teamwork, time management under pressure, languages.",
        "jobs": "Chef, Hotel / Restaurant Manager, Event Manager, "
                "Airline / Cruise Hospitality, Food Entrepreneur.",
    },
    "Sports Science & Physical Education": {
        "stream": "Any stream. Biology helps for Sports Science.",
        "start_now": "Pick one sport and train regularly, learn basics of "
                     "fitness and nutrition, and enter school or district "
                     "competitions.",
        "class_11_12": "Any stream. Take Physical Education if your "
                       "school offers it.",
        "exams": "University entrance plus physical fitness trials. Some "
                 "institutes, such as the National Sports University, "
                 "run their own tests.",
        "college": "BPEd (Bachelor of Physical Education) or B.Sc in "
                   "Sports Science / Sports Management (3-4 years).",
        "skills": "Fitness training knowledge, anatomy basics, coaching, "
                  "communication and injury prevention.",
        "jobs": "Sports Coach, Fitness Trainer, PE Teacher, Sports "
                "Analyst, Sports Manager.",
    },
    "Music & Performing Arts": {
        "stream": "Any stream. Many students continue school subjects "
                  "alongside music training.",
        "start_now": "Pick a voice or instrument and practise daily with "
                     "a good teacher. Learn basic theory and record "
                     "yourself to track progress.",
        "class_11_12": "Any stream. Take Music as a subject if offered "
                       "and continue graded or board music exams.",
        "exams": "Auditions and entrance tests at universities and music "
                 "colleges. There is no single national exam.",
        "college": "BA / B.Mus / BPA in Music (about 3 years). Do a "
                   "master's if you want to teach or perform "
                   "professionally.",
        "skills": "Daily practice, music theory, performance confidence, "
                  "basic recording or music software.",
        "jobs": "Performer, Music Teacher, Composer, Sound Engineer, "
                "Music Producer, Content Creator.",
    },
    "Social Work & Civil Services": {
        "stream": "Arts / Humanities is common (History, Political "
                  "Science, Sociology, Economics), but any stream is "
                  "allowed.",
        "start_now": "Read a newspaper daily, learn how your local "
                     "government works, and join NSS or a community "
                     "project.",
        "class_11_12": "Any stream. Arts subjects overlap well with the "
                       "civil services syllabus.",
        "exams": "After graduation: UPSC Civil Services (IAS / IPS / IFS) "
                 "and state exams like MPSC. For the degree: CUET-UG or "
                 "university entrance.",
        "college": "BA (Political Science, Sociology, Economics, History) "
                   "or BSW. UPSC needs any graduation degree and a "
                   "minimum age of 21.",
        "skills": "Reading habit, writing, current affairs, empathy, "
                  "leadership and patience.",
        "jobs": "IAS / IPS / IFS Officer, State Civil Services, NGO or "
                "Policy Analyst, Social Worker. Keep a backup plan "
                "because competition is very high.",
    },
}
