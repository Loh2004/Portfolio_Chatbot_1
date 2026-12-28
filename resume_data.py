"""
Structured Resume Knowledge Base & Humanized Conversational Engine for Lohith Sankar S
Grounded 100% in the latest official resume: Lohith_Sankar_S_Resume.pdf
Delivers warm, articulate, authentic first-person responses with contextual follow-ups.
"""

import re
from typing import Dict, Any, List, Tuple

PROFILE_DATA: Dict[str, Any] = {
    "personal": {
        "name": "Lohith Sankar S",
        "first_name": "Lohith",
        "title": "B.Tech Graduate — Computer Science & Engineering (AI)",
        "current_role": "Graduate Apprentice — Software Group (AI), KELTRON",
        "current_status": "Graduate Apprentice · SWG (AI) at KELTRON",
        "headline": "AI & Software Engineer · Graduate Apprentice at KELTRON SWG (AI) · A+ Certified in Data Science (ASAP × IISER TVM)",
        "location": "Thiruvananthapuram, Kerala, India",
        "short_location": "Thiruvananthapuram, India",
        "phone": "+91 8547111656",
        "email": "crlohithsankar@gmail.com",
        "linkedin": "https://linkedin.com/in/lohith-sankar-s-676043285",
        "linkedin_display": "linkedin.com/in/lohith-sankar-s",
        "github": "https://github.com/Loh2004",
        "github_display": "github.com/Loh2004",
        "resume_filename": "Lohith_Sankar_S_Resume.pdf",
        "summary": (
            "Computer Science & Engineering (AI) graduate currently serving as a Graduate Apprentice "
            "in the Software Group (AI) at KELTRON, with an A+ Data Science certification from ASAP Kerala "
            "& IISER Thiruvananthapuram. I enjoy turning Machine Learning, Generative AI, web technologies, "
            "and IoT hardware into practical, human-friendly systems."
        ),
    },
    "certifications": [
        {
            "title": "Advanced Course in Data Science",
            "duration_hours": "200 Hours",
            "grade": "A+ Grade",
            "issuer": "Additional Skill Acquisition Programme (ASAP) Kerala × IISER Thiruvananthapuram",
            "issuer_full": (
                "Additional Skill Acquisition Programme (ASAP) Kerala in collaboration with "
                "Indian Institute of Science Education and Research (IISER) Thiruvananthapuram"
            ),
            "period": "May 2026 – Oct 2026",
            "exact_dates": "27 May 2026 – 17 Oct 2026",
            "issued_date": "09 Dec 2026",
            "cert_no": "ASAP-IISER/DS-26014",
            "highlights": (
                "Completed an intensive 200-hour Data Science program co-delivered by ASAP Kerala and "
                "the School of Data Science, IISER Thiruvananthapuram, earning the highest A+ distinction."
            ),
        }
    ],
    "education": [
        {
            "degree": "B.Tech — Computer Science & Engineering (Artificial Intelligence)",
            "institution": "Mar Baselios College of Engineering and Technology (Autonomous), Thiruvananthapuram",
            "period": "2022 – 2026",
            "score": "CGPA: 6.58",
            "highlights": (
                "Focused on Machine Learning, Deep Learning, Generative AI, Computer Vision, "
                "Data Structures, OOP, and IoT interfacing — culminating in a peer-reviewed ICSAIC-2026 publication."
            ),
        },
        {
            "degree": "12th Standard (CBSE)",
            "institution": "Dr GR Public School, Neyyattinkara",
            "period": "2022",
            "score": "CGPA: 7.12",
            "highlights": "Higher Secondary CBSE curriculum with strong foundation in Mathematics and Sciences.",
        },
        {
            "degree": "10th Standard (CBSE)",
            "institution": "Dr GR Public School, Neyyattinkara",
            "period": "2020",
            "score": "CGPA: 8.08",
            "highlights": "Consistent academic foundation across STEM and analytical subjects.",
        },
    ],
    "experience": [
        {
            "id": "keltron",
            "role": "Graduate Apprentice — Software Group (AI)",
            "company": "Kerala State Electronics Development Corporation Ltd. (KELTRON)",
            "division": "IT Business Group (ITBG) · Software Group (AI)",
            "location": "Thiruvananthapuram, Kerala, India",
            "period": "18 Nov 2026 – 17 Nov 2027 (Present)",
            "badge": "CURRENT ROLE",
            "overview": (
                "Currently serving a one-year Graduate Apprenticeship (B.Tech CSE) under the "
                "Apprentices (Amendment) Act, 1973 in the Software Group (AI) division of KELTRON's "
                "IT Business Group (ITBG), a Government of Kerala Undertaking (ISO 9001:2015 Certified)."
            ),
            "tech_stack": [
                "Software Group (AI)",
                "Applied AI",
                "Software Engineering",
                "IT Business Group (ITBG)",
            ],
            "contributions": [
                "Serving a one-year Graduate Apprenticeship (B.Tech CSE) under the Apprentices (Amendment) Act, 1973 in the Software Group (AI) division of KELTRON's IT Business Group.",
                "Contributing to applied AI and software engineering initiatives within SWG (AI), supporting design, development, and testing workflows.",
            ],
        },
        {
            "id": "starcity",
            "role": "Junior Data Analyst Intern",
            "company": "Star City Auto Spare Parts Trading L.L.C",
            "division": "Business Analytics & Internal AI Tools",
            "location": "Dubai, UAE (Dubai & India Operations)",
            "period": "Aug 2026 – 1 month",
            "badge": "INTERNSHIP",
            "overview": (
                "Built an Automotive Quotation Optimization Engine and an in-house AI Copilot (Athena AI), "
                "supported business analytics and Excel-based reporting across the Dubai and Indian offices, "
                "and gained working exposure to SAP-based order flows and supplier portals."
            ),
            "tech_stack": [
                "Python",
                "Streamlit",
                "Pandas",
                "NumPy",
                "ReportLab",
                "Web Speech API (TTS)",
                "CSS3 Glassmorphism",
                "SAP",
            ],
            "contributions": [
                "Built an Automotive Quotation Optimization Engine & In-House AI Copilot (Athena AI) using Python, Streamlit, Pandas, NumPy, ReportLab, Web Speech API (TTS), and CSS3 Glassmorphism.",
                "Supported business analytics and Excel-based reporting for the company's operations across its Dubai and Indian offices.",
                "Gained working exposure to SAP-based order flow and supplier portals as part of operational analytics.",
            ],
        },
    ],
    "projects": [
        {
            "id": "zenguard",
            "name": "ZenGuard — Real-time AI Stress Detection & Management System",
            "short_name": "ZenGuard",
            "tagline": "Published at ICSAIC-2026 (NICHE) · Selected for MBCET 2026 Tech Exhibition",
            "category": "AI & IoT",
            "category_label": "AI Healthcare & Wearable IoT",
            "accent": "emerald",
            "featured": True,
            "stack": ["Arduino", "Python", "Random Forest", "Flutter", "Firebase", "IoT", "Gemini API"],
            "description": (
                "A wearable IoT health platform that continuously monitors physiological signals — heart rate, "
                "Electrodermal Activity (EDA), temperature, and motion — to predict stress in real time via "
                "Machine Learning, visualized on a Flutter app paired with a Gemini-powered AI chatbot."
            ),
            "key_features": [
                "Multi-sensor wearable hardware built around Arduino to capture live heart rate, EDA, temperature, and motion.",
                "Real-time stress prediction pipeline trained with a Scikit-Learn Random Forest classifier.",
                "Live telemetry streaming and cloud sync powered by Firebase.",
                "Clean Flutter companion app displaying live stress insights alongside a Gemini API support chatbot.",
            ],
            "publication": "Published at ICSAIC-2026 (NICHE) and selected for the MBCET 2026 Tech Exhibition.",
            "ask_prompt": "Walk me through ZenGuard",
        },
        {
            "id": "genei",
            "name": "Genei — Autonomous AI Voice Assistant & Cognitive Reasoning Engine",
            "short_name": "Genei",
            "tagline": "Executive AI Assistant · DeepSeek-R1 & Gemini Reasoning · Native Desktop Control",
            "category": "Generative AI",
            "category_label": "Generative AI & Voice Agents",
            "accent": "sky",
            "featured": True,
            "stack": [
                "Python",
                "Streamlit",
                "DeepSeek-R1 (OpenRouter)",
                "Google Gemini API",
                "PyPDF",
                "Edge Neural TTS",
                "Windows APIs",
            ],
            "description": (
                "An executive AI voice assistant pairing DeepSeek-R1 and Google Gemini reasoning with a "
                "ChatGPT-style multi-session memory hub, an automated PDF Document Tutor for grounded Q&A "
                "masterclasses, studio neural voice synthesis, and native Windows desktop automation."
            ),
            "key_features": [
                "Dual cognitive reasoning engine leveraging DeepSeek-R1 (OpenRouter) and Google Gemini API.",
                "Multi-session conversational memory hub with dynamic auto-titling for effortless context recall.",
                "Automated Document Tutor ingesting multi-page PDFs via PyPDF for grounded Q&A masterclasses.",
                "Zero-latency studio neural voice synthesis via Edge Neural TTS and native Windows automation (Spotify controls, app launchers, Action Center alerts).",
            ],
            "ask_prompt": "How does Genei AI work?",
        },
        {
            "id": "footlink",
            "name": "FootLink — Football Transfer Market System",
            "short_name": "FootLink",
            "tagline": "Full-Stack ML Web Platform for Data-Driven Club Recruitment",
            "category": "Machine Learning",
            "category_label": "Machine Learning & Sports Analytics",
            "accent": "amber",
            "featured": False,
            "stack": ["Python", "Flask", "Random Forest", "Scikit-learn", "Pandas", "HTML/CSS"],
            "description": (
                "A full-stack machine learning web platform that evaluates player statistics and market dynamics "
                "to recommend optimal football transfers for data-driven club decisions."
            ),
            "key_features": [
                "Structured player data processing and feature engineering pipeline built with Pandas.",
                "Random Forest predictive modeling in Scikit-learn to estimate fair transfer valuations and fit.",
                "Interactive Flask web interface enabling clubs to shortlist optimal recruitment targets.",
            ],
            "ask_prompt": "Tell me about FootLink",
        },
        {
            "id": "ecoranger",
            "name": "Autonomous Wildlife Sanctuary Tour Guide Vehicle",
            "short_name": "Wildlife Tour Rover",
            "tagline": "Semi-Autonomous Edge-AI Rover with Real-Time YOLOv8 Detection & Voice Guide",
            "category": "Robotics & CV",
            "category_label": "Robotics, Computer Vision & IoT",
            "accent": "violet",
            "featured": False,
            "stack": ["YOLOv8", "Python", "OpenCV", "Raspberry Pi", "IoT", "TTS"],
            "description": (
                "A semi-autonomous robotic tour guide vehicle built on Raspberry Pi that identifies wildlife "
                "species in real time using YOLOv8 and OpenCV, automatically narrating voice-assisted "
                "information to sanctuary visitors."
            ),
            "key_features": [
                "Real-time edge computer vision powered by YOLOv8 and OpenCV running directly on Raspberry Pi.",
                "Hardware-software IoT integration connecting camera feeds, mobility control, and audio playback.",
                "Automated voice-assisted commentary delivering informative wildlife facts on detection.",
            ],
            "ask_prompt": "Tell me about the Wildlife Tour Guide Vehicle",
        },
    ],
    "skills": {
        "fundamentals": [
            "Machine Learning",
            "Deep Learning",
            "Data Science",
            "Generative AI (LLMs & RAG)",
            "SQL",
            "Data Structures",
            "OOP Concepts",
            "Excel",
        ],
        "languages": ["Python", "Java", "C"],
        "web_and_apps": ["Streamlit", "Flask", "HTML/CSS", "JavaScript (React)", "Flutter"],
        "databases": ["MySQL", "MongoDB"],
        "other_technical": ["IoT Interfacing", "GUI Development", "2D Animation"],
        "soft_skills": ["Teamwork", "Problem-Solving", "Adaptability"],
    },
    "additional": {
        "languages_spoken": ["Malayalam (Native)", "English (Fluent)", "Hindi (Conversational)"],
        "interests_and_hobbies": [
            {
                "name": "Pencil Sketching",
                "icon": "✏️",
                "note": "Drawing detailed sketches — great training for patience, observation, and visual craft.",
            },
            {
                "name": "Singing",
                "icon": "🎙️",
                "note": "Unwinding with melodies and exploring music across genres.",
            },
            {
                "name": "Gaming",
                "icon": "🎮",
                "note": "Appreciating interactive worlds, strategy, and thoughtful user experiences.",
            },
            {
                "name": "Cooking",
                "icon": "🍳",
                "note": "Experimenting with flavors — much like iterating on an engineering recipe.",
            },
            {
                "name": "Researching",
                "icon": "🔬",
                "note": "Staying curious about emerging AI papers, architectures, and practical tools.",
            },
        ],
        "publications": [
            "ICSAIC-2026 (NICHE): Published research on ZenGuard — Real-time AI Stress Detection & Management System."
        ],
        "exhibitions": [
            "MBCET 2026 Tech Exhibition: Official showcase selection for ZenGuard."
        ],
    },
}


def _has_intent(text: str, patterns: List[str]) -> bool:
    """Whole-word / phrase boundary matcher to prevent false substring triggers."""
    text = text.lower()
    for pattern in patterns:
        pattern = pattern.strip().lower()
        if not pattern:
            continue
        words = pattern.split()
        escaped_words = [re.escape(w) for w in words]
        regex_pattern = r"\b" + r"\s+".join(escaped_words) + r"\b"
        if re.search(regex_pattern, text):
            return True
    return False


def get_rule_based_answer(query: str) -> str:
    """
    Returns a warm, articulate, conversational first-person answer grounded strictly
    in Lohith Sankar S's updated resume (Lohith_Sankar_S_Resume.pdf).
    Note: Deliberately does NOT disclose internal KELTRON projects.
    """
    q = query.lower().strip()

    # 1. KELTRON / SWG (AI) / CURRENT ROLE / APPRENTICESHIP
    if _has_intent(
        q,
        [
            "keltron",
            "swg",
            "swg(ai)",
            "software group",
            "apprentice",
            "apprenticeship",
            "itbg",
            "it business group",
            "credit period",
            "current job",
            "currently working",
            "where do you work",
            "working now",
            "present role",
            "what do you do now",
        ],
    ):
        return (
            "### 🏛️ Graduate Apprentice — Software Group (AI) at KELTRON\n"
            "**Kerala State Electronics Development Corporation Ltd. (KELTRON) — IT Business Group (ITBG), Thiruvananthapuram**  \n"
            "🗓️ **Apprenticeship Credit Period:** `18 Nov 2026 – 17 Nov 2027 (Present)`\n\n"
            "Right now, I'm serving a one-year **Graduate Apprenticeship (B.Tech CSE)** under the "
            "Apprentices (Amendment) Act, 1973 in the **Software Group (AI)** — `SWG (AI)` — division "
            "of KELTRON's IT Business Group in Thiruvananthapuram.\n\n"
            "Day-to-day, I contribute to applied AI and software engineering initiatives within SWG (AI), "
            "supporting design, development, and testing workflows alongside experienced engineers.\n\n"
            "*(I keep internal work details private out of respect for organizational guidelines — "
            "if you'd like to explore my public builds, ask me about **ZenGuard**, **Genei**, **FootLink**, or **Athena AI**!)*"
        )

    # 2. ASAP KERALA / IISER THIRUVANANTHAPURAM / DATA SCIENCE CERTIFICATE
    if _has_intent(
        q,
        [
            "iiser",
            "asap",
            "certificate",
            "certification",
            "certifications",
            "course",
            "data science",
            "200 hours",
            "200 hour",
            "a+",
            "a plus",
            "grade",
            "26014",
        ],
    ):
        return (
            "### 🏅 Advanced Course in Data Science (200 Hours) — Grade: A+\n"
            "**ASAP Kerala × Indian Institute of Science Education and Research (IISER) Thiruvananthapuram**  \n"
            "🗓️ **Completed:** `27 May 2026 – 17 Oct 2026` &nbsp;|&nbsp; 📜 **Cert No:** `ASAP-IISER/DS-26014`\n\n"
            "One milestone I'm really proud of is completing the intensive **200-hour Advanced Course in Data Science**, "
            "conducted by the **Additional Skill Acquisition Programme (ASAP) Kerala** in collaboration with "
            "**IISER Thiruvananthapuram**.\n\n"
            "I graduated with an **A+ grade** (certificate issued December 2026). The program sharpened my "
            "practical foundations across statistical thinking, data pipelines, Machine Learning, and Deep Learning, "
            "complementing my B.Tech in CSE (AI) and my current role in KELTRON's Software Group (AI)."
        )

    # 3. SPECIFIC PROJECTS & RESEARCH
    # 3a. ZenGuard
    if _has_intent(
        q,
        [
            "zenguard",
            "zen guard",
            "stress",
            "wearable",
            "icsaic",
            "niche",
            "exhibition",
            "paper",
            "research",
            "publish",
            "published",
            "health",
        ],
    ):
        return (
            "### 🛡️ ZenGuard — Real-time AI Stress Detection & Management System\n"
            "**Published at ICSAIC-2026 (NICHE) · Selected for MBCET 2026 Tech Exhibition**\n\n"
            "**ZenGuard** is close to my heart because it brings AI and hardware together for everyday human well-being. "
            "Our work was published at **ICSAIC-2026 (NICHE)** and selected for showcase at the **MBCET 2026 Tech Exhibition**.\n\n"
            "**How it comes together:**\n"
            "1. **Wearable Sensing:** An **Arduino** rig continuously tracks heart rate, Electrodermal Activity (EDA), body temperature, and motion.\n"
            "2. **ML Stress Prediction:** Live readings feed a **Random Forest** classifier in Python to detect stress states in real time.\n"
            "3. **Mobile Experience & AI Support:** Telemetry syncs through **Firebase** to a **Flutter** app, complete with a **Gemini API** chatbot to help users unwind when stress spikes.\n\n"
            "🛠️ **Stack:** `Arduino` · `Python` · `Random Forest` · `Flutter` · `Firebase` · `IoT` · `Gemini API`"
        )

    # 3b. Star City Auto / Athena AI / Dubai Internship
    if _has_intent(
        q,
        ["star city", "athena", "athena ai", "internship", "intern", "dubai", "quotation", "sap", "spare parts"],
    ):
        return (
            "### 🌍 Junior Data Analyst Intern — Star City Auto Spare Parts Trading L.L.C\n"
            "**Dubai, UAE (Dubai & India Offices) · Aug 2026 (1 month)**\n\n"
            "Before joining KELTRON, I interned with **Star City Auto Spare Parts Trading L.L.C** in Dubai, "
            "where I blended business analytics with hands-on AI tool-building:\n\n"
            "• **Athena AI & Quotation Optimization Engine:** Built an Automotive Quotation Optimization Engine and an in-house AI Copilot (*Athena AI*) using Python, Streamlit, Pandas, NumPy, ReportLab, Web Speech API (TTS), and CSS3 Glassmorphism.\n"
            "• **Cross-Office Analytics:** Supported business analytics and Excel-based operational reporting across both the Dubai and Indian offices.\n"
            "• **SAP Exposure:** Gained working exposure to SAP-based order flow and supplier portals as part of operational analytics.\n\n"
            "🛠️ **Tech Stack:** `Python` · `Streamlit` · `Pandas` · `NumPy` · `ReportLab` · `Web Speech API (TTS)` · `CSS3 Glassmorphism` · `SAP`"
        )

    # 3c. General Work Experience (BOTH KELTRON + Star City Auto)
    if _has_intent(q, ["experience", "work experience", "career", "journey", "work history", "job", "roles"]):
        return (
            "### 💼 My Professional Experience\n\n"
            "1. **🏛️ Graduate Apprentice — Software Group (AI)** *(Current)*  \n"
            "   **KELTRON — IT Business Group (ITBG), Thiruvananthapuram** · `18 Nov 2026 – 17 Nov 2027 (Present)`  \n"
            "   Serving a one-year Graduate Apprenticeship (B.Tech CSE) under the Apprentices (Amendment) Act, 1973 in SWG (AI), contributing to applied AI and software engineering design, development, and testing workflows.\n\n"
            "2. **🌍 Junior Data Analyst Intern**  \n"
            "   **Star City Auto Spare Parts Trading L.L.C (Dubai, UAE)** · `Aug 2026 – 1 month`  \n"
            "   Built an Automotive Quotation Optimization Engine & In-House AI Copilot (**Athena AI**), supported cross-office Excel business analytics across Dubai & India, and worked around SAP-based order flow and supplier portals.\n\n"
            "Plus, I earned an **A+ grade** in the 200-hour **Advanced Course in Data Science** from **ASAP Kerala & IISER Thiruvananthapuram** (`May – Oct 2026`)."
        )

    # 3d. Genei
    if _has_intent(
        q,
        ["genei", "jarvis", "voice", "voice assistant", "deepseek", "cognitive", "document tutor", "desktop automation", "spotify"],
    ):
        return (
            "### ⚡ Genei — Autonomous AI Voice Assistant & Cognitive Reasoning Engine\n\n"
            "**Genei** started from a simple question: *what if a desktop AI assistant actually reasoned deeply, taught you from your own PDFs, spoke naturally, and controlled your computer seamlessly?*\n\n"
            "**What I built into Genei:**\n"
            "• **Dual Reasoning Brain:** Powered by **DeepSeek-R1 (OpenRouter)** and **Google Gemini API**.\n"
            "• **Multi-Session Memory Hub:** ChatGPT-style conversation management with dynamic auto-titling.\n"
            "• **Document Tutor:** Multi-page PDF ingestion via **PyPDF** for grounded Q&A masterclasses.\n"
            "• **Zero-Latency Neural Voice & Desktop Control:** Studio neural speech via **Edge Neural TTS**, plus native **Windows API** integration for Spotify playback, app launchers, and scheduled Action Center alerts.\n\n"
            "🛠️ **Stack:** `Python` · `Streamlit` · `DeepSeek-R1` · `Gemini API` · `PyPDF` · `Edge Neural TTS` · `Windows APIs`"
        )

    # 3e. FootLink
    if _has_intent(q, ["footlink", "foot link", "football", "soccer", "transfer", "market", "player", "scout"]):
        return (
            "### ⚽ FootLink — Football Transfer Market System\n\n"
            "**FootLink** is a full-stack ML web platform built to help football clubs make smarter, data-driven recruitment calls.\n\n"
            "Using **Pandas** and **Scikit-learn (Random Forest)** behind a clean **Flask** and HTML/CSS web interface, "
            "it analyzes player metrics to recommend optimal transfer targets matched to a club's goals.\n\n"
            "🛠️ **Stack:** `Python` · `Flask` · `Random Forest` · `Scikit-learn` · `Pandas` · `HTML/CSS`"
        )

    # 3f. Autonomous Wildlife Sanctuary Tour Guide Vehicle / EcoRanger
    if _has_intent(
        q,
        ["ecoranger", "eco ranger", "wildlife", "sanctuary", "tour guide", "vehicle", "rover", "yolo", "yolov8", "raspberry", "animal"],
    ):
        return (
            "### 🚙 Autonomous Wildlife Sanctuary Tour Guide Vehicle\n\n"
            "A semi-autonomous robotic guide built to make wildlife sanctuaries more informative and interactive without disrupting nature.\n\n"
            "Running **YOLOv8** and **OpenCV** directly on a **Raspberry Pi**, the vehicle detects animals in real time "
            "and triggers voice-assisted **TTS** narration so visitors learn about species the moment they appear.\n\n"
            "🛠️ **Stack:** `YOLOv8` · `Python` · `OpenCV` · `Raspberry Pi` · `IoT` · `TTS`"
        )

    # 4. GENERAL PROJECTS OVERVIEW (Strictly the 4 resume projects — no Keltron projects)
    if _has_intent(q, ["project", "projects", "portfolio", "built", "build", "worked on", "creations", "applications"]):
        return (
            "### 🚀 Featured Projects\n\n"
            "Here are the four flagship builds highlighted on my resume:\n\n"
            "1. **🛡️ ZenGuard** — Wearable AI stress detection & management system (`Arduino`, `Random Forest`, `Flutter`, `Firebase`, `Gemini API`). *Published at ICSAIC-2026 & selected for MBCET 2026 Tech Exhibition.*\n"
            "2. **⚡ Genei** — Autonomous AI voice assistant & cognitive reasoning engine (`DeepSeek-R1`, `Gemini API`, `PyPDF`, `Edge Neural TTS`, `Windows APIs`).\n"
            "3. **⚽ FootLink** — Full-stack ML web platform recommending optimal football transfers (`Python`, `Flask`, `Random Forest`, `Scikit-learn`, `Pandas`).\n"
            "4. **🚙 Autonomous Wildlife Sanctuary Tour Guide Vehicle** — Semi-autonomous rover with real-time `YOLOv8` & `OpenCV` animal identification on `Raspberry Pi` plus voice narration.\n\n"
            "*(I also built **Athena AI** & an Automotive Quotation Optimization Engine during my Dubai internship at Star City Auto!)*  \n"
            "Curious about the architecture behind any of these? Just ask!"
        )

    # 5. TECHNICAL SKILLS & STACK
    if _has_intent(
        q,
        [
            "skill",
            "skills",
            "stack",
            "tech",
            "languages",
            "programming",
            "framework",
            "frameworks",
            "database",
            "databases",
            "tools",
            "iot",
            "ml",
            "ai",
            "technologies",
            "tech stack",
        ],
    ):
        return (
            "### 🛠️ My Technical Toolbelt\n\n"
            "• **Fundamentals:** Machine Learning, Deep Learning, Data Science, Generative AI (LLMs & RAG), SQL, Data Structures, OOP Concepts, Excel\n"
            "• **Languages:** Python, Java, C\n"
            "• **Web & App:** Streamlit, Flask, HTML/CSS, JavaScript (React), Flutter\n"
            "• **Databases:** MySQL, MongoDB\n"
            "• **Hardware & Creative:** IoT Interfacing (Arduino, Raspberry Pi), GUI Development, 2D Animation\n"
            "• **Soft Skills:** Teamwork, Problem-Solving, Adaptability\n\n"
            "My **A+ grade** in the 200-hour ASAP Kerala × IISER Thiruvananthapuram Data Science course also gave me deep hands-on rigor in ML workflows and evaluation."
        )

    # 6. EDUCATION & ACADEMICS
    if _has_intent(
        q,
        ["education", "college", "degree", "university", "mbcet", "school", "cgpa", "btech", "b.tech", "study", "studied", "academics", "marks", "grades", "graduate"],
    ):
        return (
            "### 🎓 Education & Credentials\n\n"
            "• **B.Tech — CSE (Artificial Intelligence)** (`2022 – 2026`)  \n"
            "  *Mar Baselios College of Engineering and Technology (Autonomous), Thiruvananthapuram* · **CGPA: 6.58**\n\n"
            "• **Advanced Course in Data Science (200 Hours)** (`May 2026 – Oct 2026`)  \n"
            "  *ASAP Kerala × IISER Thiruvananthapuram* · **Grade: A+** (`Cert No: ASAP-IISER/DS-26014`)\n\n"
            "• **12th Standard (CBSE) — 2022** · *Dr GR Public School, Neyyattinkara* · **CGPA: 7.12**\n"
            "• **10th Standard (CBSE) — 2020** · *Dr GR Public School, Neyyattinkara* · **CGPA: 8.08**"
        )

    # 7. RESUME & CV DOWNLOAD
    if _has_intent(q, ["resume", "cv", "download", "pdf", "file", "document"]):
        return (
            "### 📄 Latest Official Resume\n\n"
            "My updated resume (`Lohith_Sankar_S_Resume.pdf`) is built right into this portfolio:\n\n"
            "• Click **Download Resume (PDF)** in the left profile panel or the hero header for an instant copy.\n"
            "• Switch to the **📄 Resume** tab above to preview the full formatted A4 page right here in the app.\n\n"
            "It includes my current **KELTRON SWG (AI)** apprenticeship (`18 Nov 2026 – 17 Nov 2027`), "
            "my **ASAP Kerala × IISER Thiruvananthapuram A+ Data Science** certification, my Dubai internship, "
            "published research, and projects."
        )

    # 8. CONTACT & SOCIALS
    if _has_intent(
        q,
        ["contact", "email", "phone", "number", "reach", "call", "message", "github", "linkedin", "hire", "talk", "touch", "location", "connect"],
    ):
        return (
            "### 📫 Let's Connect!\n\n"
            "I'd love to hear from you — whether it's about AI engineering, software craft, or an interesting idea worth exploring:\n\n"
            "• **Email:** [crlohithsankar@gmail.com](mailto:crlohithsankar@gmail.com)\n"
            "• **Phone:** `+91 8547111656`\n"
            "• **LinkedIn:** [linkedin.com/in/lohith-sankar-s](https://linkedin.com/in/lohith-sankar-s-676043285)\n"
            "• **GitHub:** [github.com/Loh2004](https://github.com/Loh2004)\n"
            "• **Based in:** Thiruvananthapuram, Kerala, India"
        )

    # 9. HOBBIES & HUMAN SIDE
    if _has_intent(
        q,
        ["hobby", "hobbies", "interest", "interests", "sketch", "sketching", "sing", "singing", "cook", "cooking", "gaming", "game", "languages known", "free time", "outside work", "fun"],
    ):
        return (
            "### 🎨 Beyond the Keyboard\n\n"
            "When I step away from models and editors, here's what keeps me grounded and inspired:\n\n"
            "• **✏️ Pencil Sketching:** Slowing down to capture portraits and shading on paper.\n"
            "• **🎙️ Singing:** Always humming or exploring music across genres.\n"
            "• **🎮 Gaming:** Diving into story-driven and tactical games.\n"
            "• **🍳 Cooking:** Trying out new recipes and tweaking ingredients until they click.\n"
            "• **🔬 Researching:** Reading up on new AI ideas just for the joy of understanding how they work.\n\n"
            "🗣️ **Languages I speak:** Malayalam (native), English, and Hindi."
        )

    # 10. SELF INTRODUCTION / BIO
    if _has_intent(
        q,
        ["who is lohith", "who are you", "about yourself", "tell me about yourself", "introduce yourself", "about you", "bio", "summary", "background", "who are u"],
    ):
        return (
            "Hey! I'm **Lohith Sankar S** — a B.Tech **Computer Science & Engineering (AI)** graduate from "
            "Mar Baselios College of Engineering and Technology (MBCET), Thiruvananthapuram.\n\n"
            "🏛️ Right now, I'm serving as a **Graduate Apprentice in the Software Group (AI)** at **KELTRON** "
            "(IT Business Group, `18 Nov 2026 – 17 Nov 2027`), right after completing an intensive 200-hour "
            "**Advanced Course in Data Science** with an **A+ grade** from **ASAP Kerala & IISER Thiruvananthapuram**.\n\n"
            "💡 What excites me most is building complete, human-useful systems — whether that's a published wearable "
            "stress monitor (**ZenGuard**), an executive voice copilot (**Genei**), an enterprise quotation assistant "
            "built in Dubai (**Athena AI**), or a real-time wildlife guide rover.\n\n"
            "And off the clock? Pencil sketching, singing, cooking, gaming, and chasing down interesting research!"
        )

    # 11. GREETINGS
    if _has_intent(
        q,
        ["hi", "hello", "hey", "good morning", "good afternoon", "good evening", "greetings", "sup", "wassup", "howdy", "namaste"],
    ):
        return (
            "Hey there — welcome in! 👋\n\n"
            "I'm **Lohith's interactive portfolio twin**. I'm a B.Tech CSE (AI) graduate currently serving in "
            "**KELTRON's Software Group (AI)** and freshly certified with an **A+ in Data Science** from "
            "**ASAP Kerala × IISER Thiruvananthapuram**.\n\n"
            "Ask me anything about my journey — like my current apprenticeship, my IISER certification, "
            "published research (**ZenGuard**), **Genei**, my Dubai internship, or what I love doing outside tech!"
        )

    # 12. GRACEFUL HUMAN FALLBACK
    return (
        "Thanks for asking! 😊 I stay strictly grounded in Lohith's verified resume so every answer you get is accurate.\n\n"
        "Here are a few things I can tell you right away:\n"
        "• My current role in **KELTRON's Software Group (AI)** (`Nov 2026 – Nov 2027`)\n"
        "• My **A+ Data Science certification** from **ASAP Kerala & IISER Thiruvananthapuram**\n"
        "• My published research (**ZenGuard**) and builds (**Genei**, **FootLink**, **Wildlife Tour Rover**)\n"
        "• My Dubai internship & **Athena AI**, my **skills**, **education**, or **contact details**\n\n"
        "Pick any quick prompt above or ask in your own words!"
    )


def get_followup_suggestions(last_query: str) -> List[str]:
    """Returns 3 crisp contextual follow-up prompts that never clip on laptop widths."""
    q = (last_query or "").lower()
    if _has_intent(q, ["keltron", "swg", "apprentice", "experience", "work"]):
        return [
            "IISER Data Science A+",
            "Walk me through ZenGuard",
            "Core tech stack",
        ]
    if _has_intent(q, ["iiser", "asap", "certificate", "data science"]):
        return [
            "Role at KELTRON SWG (AI)",
            "Dubai internship & Athena AI",
            "How does Genei AI work?",
        ]
    if _has_intent(q, ["zenguard", "genei", "footlink", "wildlife", "ecoranger", "project"]):
        return [
            "Role at KELTRON SWG (AI)",
            "Core tech stack",
            "Hobbies beyond coding",
        ]
    if _has_intent(q, ["contact", "resume", "cv", "hire"]):
        return [
            "Who is Lohith?",
            "Role at KELTRON SWG (AI)",
            "IISER Data Science A+",
        ]
    return [
        "Role at KELTRON SWG (AI)",
        "IISER Data Science A+",
        "Walk me through ZenGuard",
    ]
