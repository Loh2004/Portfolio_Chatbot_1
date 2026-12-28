"""
Structured Resume & LinkedIn Knowledge Base + Humanized Conversational Engine
for Lohith Sankar S.
Grounded 100% in Lohith_Sankar_S_Resume.pdf and public LinkedIn highlights.
Strictly keeps internal KELTRON projects private.
"""

import re
from typing import Dict, Any, List

PROFILE_DATA: Dict[str, Any] = {
    "personal": {
        "name": "Lohith Sankar S",
        "first_name": "Lohith",
        "title": "B.Tech Graduate — Computer Science & Engineering (AI)",
        "current_role": "Graduate Apprentice — Software Group (AI), KELTRON",
        "current_status": "KELTRON · Software Group (AI)",
        "headline": "AI & Software Developer Graduate Apprentice at KELTRON (SWG – AI) · A+ Data Science (ASAP × IISER TVM)",
        "location": "Thiruvananthapuram, Kerala, India",
        "short_location": "Thiruvananthapuram, India",
        "phone": "+91 8547111656",
        "email": "crlohithsankar@gmail.com",
        "linkedin": "https://linkedin.com/in/lohith-sankar-s-676043285",
        "linkedin_display": "linkedin.com/in/lohith-sankar-s",
        "github": "https://github.com/Loh2004",
        "github_display": "github.com/Loh2004",
        "portfolio_url": "https://lohithportfoliobotai.streamlit.app",
        "resume_filename": "Lohith_Sankar_S_Resume.pdf",
        "philosophy": (
            "I'm someone who likes figuring out how things work — and then building something useful with that "
            "understanding. I'm drawn to projects where AI meets the real world: not just models on a screen, "
            "but systems people can actually wear, drive, or rely on."
        ),
        "summary": (
            "Computer Science & Engineering (AI) graduate serving as a Graduate Apprentice in the Software Group (AI) "
            "at KELTRON, with an A+ Data Science certification from ASAP Kerala & IISER Thiruvananthapuram. "
            "Focused on turning Machine Learning, Generative AI, web technologies, and IoT into practical systems "
            "that catch problems early, save time, and make everyday tools smarter."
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
            "metrics": ["200 Hours", "Grade: A+", "PyTorch Capstone · 82.1% Val Acc", "11 → 6 Feature Pruning"],
            "highlights": (
                "Completed an intensive 200-hour Data Science program co-delivered by ASAP Kerala and "
                "the School of Data Science, IISER Thiruvananthapuram, earning an A+ grade. Culminated in a "
                "PyTorch Deep Learning Loan Approval Prediction pipeline (82.1% validation accuracy across 614 "
                "records with strict leakage prevention and zero accuracy drop when pruning from 11 to 6 features)."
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
                "Focused on Machine Learning, Deep Learning, Generative AI, Computer Vision, Data Structures, "
                "OOP, and IoT interfacing — recognized for academic achievement, authored a 26-page technical "
                "seminar on 'YOLO and Its Versions', and published ZenGuard at ICSAIC-2026."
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
            "division": "Operational Analytics & Internal Automation",
            "location": "Dubai, UAE (Cross-Office Operations)",
            "period": "Aug 2026 – 1 month",
            "badge": "PRIOR EXPERIENCE",
            "overview": (
                "Built an Automotive Quotation Optimization Engine and in-house AI Copilot (Athena AI), "
                "supported business analytics and Excel-based operational reporting across offices, "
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
                "Built an Automotive Quotation Optimization Engine & In-House AI Copilot (Athena AI) reducing multi-line quotation turnaround with deterministic optimization and automated PDF quotes.",
                "Supported business analytics and Excel-based reporting for operational tracking across offices.",
                "Gained working exposure to SAP-based order flow and supplier portals as part of operational analytics.",
            ],
        },
    ],
    "projects": [
        {
            "id": "zenguard",
            "name": "ZenGuard & Zenbot — Real-time AI Stress Detection & Management",
            "short_name": "ZenGuard",
            "tagline": "Published at ICSAIC-2026 (NICHE, Apr 2026) · Selected for MBCET 2026 Tech Exhibition",
            "category": "AI & IoT",
            "category_label": "AI Healthcare & Wearable IoT",
            "metrics": ["ICSAIC-2026 Published", "MBCET 2026 Tech Expo", "Zenbot GenAI Companion"],
            "stack": ["Arduino", "Python", "Random Forest", "Flutter", "Firebase", "IoT", "Gemini API", "Streamlit"],
            "description": (
                "A wearable IoT health system that reads heart rate, Electrodermal Activity (EDA), body temperature, "
                "and motion to flag psychological stress in real time via Machine Learning — paired with a Flutter "
                "dashboard and upgraded with Zenbot, a Gemini-powered companion offering 3-pillar calming interventions."
            ),
            "key_features": [
                "Multi-sensor wearable hardware built around Arduino to capture live heart rate, EDA, temperature, and motion.",
                "Real-time stress prediction pipeline trained with a Scikit-Learn Random Forest classifier and synced via Firebase.",
                "Mobile companion built with Flutter alongside Zenbot (Gemini API with auto-fallback) delivering physiological breath resets, cognitive reframing, and somatic exercises in text & voice modes.",
                "Accepted and published in the ICSAIC-2026 (NICHE) conference proceedings and selected for the MBCET 2026 Tech Exhibition.",
            ],
            "publication": "Published at ICSAIC-2026 (NICHE) and selected for the MBCET 2026 Tech Exhibition.",
            "ask_prompt": "Walk me through ZenGuard & Zenbot",
        },
        {
            "id": "genei",
            "name": "Genei — Autonomous AI Voice Assistant & Cognitive Reasoning Engine",
            "short_name": "Genei",
            "tagline": "Dual-Engine Reasoning (DeepSeek-R1 + Gemini) · Grounded PDF Tutor · Native Desktop Control",
            "category": "Generative AI",
            "category_label": "Generative AI & Voice Agents",
            "metrics": ["Dual LLM Core", "PDF RAG Masterclass", "Zero-Latency Neural TTS"],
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
                "An executive AI desktop assistant combining DeepSeek-R1 and Google Gemini reasoning with a "
                "ChatGPT-style multi-session memory hub, an automated PDF Document Tutor with grounded Q&A "
                "masterclasses, studio neural voice synthesis, and native Windows desktop automation."
            ),
            "key_features": [
                "Dual cognitive reasoning engine orchestrating DeepSeek-R1 (OpenRouter) and Google Gemini API with Wikipedia + Gemini knowledge synthesis.",
                "Multi-session conversational memory hub with dynamic auto-titling for structured long-term context.",
                "Automated Document Tutor ingesting multi-page PDFs via PyPDF for grounded Q&A and audio-assisted study masterclasses.",
                "Zero-latency studio neural voice synthesis via Edge Neural TTS plus native Windows automation (Spotify controls, app launchers, Action Center alerts).",
            ],
            "ask_prompt": "How does Genei AI work?",
        },
        {
            "id": "footlink",
            "name": "FootLink — AI Football Transfer Intelligence System",
            "short_name": "FootLink",
            "tagline": "24,000+ Players · 65 Leagues · Sub-15ms Search · Random Forest Valuation (R² = 0.8947)",
            "category": "Machine Learning",
            "category_label": "Machine Learning & Sports Analytics",
            "metrics": ["24,000+ Players", "65 Leagues", "R² = 0.8947", "<15ms Search"],
            "stack": ["Python", "Flask", "Random Forest", "Scikit-learn", "Pandas", "Chart.js", "HTML/CSS"],
            "description": (
                "A full-stack ML scouting and transfer intelligence platform indexing 24,000+ players across 65 "
                "leagues with <15ms search latency, fair market value regression (R² = 0.8947), 'Moneyball' "
                "undervalued bargain discovery, and Cosine Similarity tactical replacement matching."
            ),
            "key_features": [
                "Indexes 24,000+ football players across 65 leagues with sub-15ms interactive search and filtering.",
                "Random Forest regression pipeline achieving R² = 0.8947 on fair transfer market value prediction.",
                "Cosine Similarity replacement finder and 'Moneyball' bargain detector helping clubs identify high-ROI signings.",
                "Interactive Flask + Chart.js web portal for visual player comparison and data-driven recruitment.",
            ],
            "ask_prompt": "Tell me about FootLink",
        },
        {
            "id": "ecoranger",
            "name": "Autonomous Wildlife Sanctuary Tour Guide Vehicle",
            "short_name": "Wildlife Tour Rover",
            "tagline": "Semi-Autonomous Edge-AI Rover · Real-Time YOLOv8 Detection & Voice Narration",
            "category": "Robotics & CV",
            "category_label": "Robotics, Computer Vision & IoT",
            "metrics": ["YOLOv8 Edge CV", "Raspberry Pi Rover", "26-Page YOLO Seminar"],
            "stack": ["YOLOv8", "Python", "OpenCV", "Raspberry Pi", "IoT", "TTS"],
            "description": (
                "A semi-autonomous robotic tour guide vehicle built on Raspberry Pi that identifies wildlife "
                "species in real time using YOLOv8 and OpenCV, delivering synchronized voice-assisted educational "
                "commentary to sanctuary visitors — backed by an in-depth 26-page academic seminar on YOLO architectures."
            ),
            "key_features": [
                "Real-time edge computer vision powered by YOLOv8 and OpenCV running directly on Raspberry Pi.",
                "End-to-end hardware-software IoT integration connecting camera feeds, rover mobility, and audio output.",
                "Automated voice-assisted commentary delivering informative wildlife facts upon species detection.",
                "Complemented by a 26-page technical seminar report ('YOLO and Its Versions') analyzing real-time detector evolution and accuracy/speed trade-offs.",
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
            "Computer Vision (YOLOv8)",
            "SQL",
            "Data Structures",
            "OOP Concepts",
            "Excel & Business Analytics",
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
            "ICSAIC-2026 (NICHE, Apr 2026): Published research on ZenGuard — Real-time AI Stress Detection & Management System."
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
    Returns a warm, articulate, first-person response grounded strictly in
    Lohith Sankar S's updated resume and public LinkedIn highlights.
    Internal KELTRON projects remain strictly private.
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
            "🗓️ **Apprenticeship Period:** `18 Nov 2026 – 17 Nov 2027 (Present)`\n\n"
            "Right now, I'm serving a one-year **Graduate Apprenticeship (B.Tech CSE)** under the "
            "Apprentices (Amendment) Act, 1973 in the **Software Group (AI)** — `SWG (AI)` — division "
            "of KELTRON's IT Business Group in Thiruvananthapuram.\n\n"
            "Within SWG (AI), I contribute to applied AI and software engineering initiatives — supporting "
            "design, development, and testing workflows while growing alongside a collaborative engineering team.\n\n"
            "*(I keep internal workplace projects private out of respect for organizational guidelines — "
            "for my public engineering builds, ask me about **ZenGuard**, **Genei**, **FootLink**, or the **Wildlife Tour Guide Vehicle**!)*"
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
            "loan approval",
            "pytorch",
        ],
    ):
        return (
            "### 🏅 Advanced Course in Data Science (200 Hours) — Grade: A+\n"
            "**ASAP Kerala × Indian Institute of Science Education and Research (IISER) Thiruvananthapuram**  \n"
            "🗓️ **Completed:** `27 May 2026 – 17 Oct 2026` &nbsp;|&nbsp; 📜 **Cert No:** `ASAP-IISER/DS-26014`\n\n"
            "I completed this intensive **200-hour Data Science program** conducted by **ASAP Kerala** in collaboration "
            "with the **School of Data Science, IISER Thiruvananthapuram**, graduating with an **A+ grade**.\n\n"
            "**Capstone Highlight:** Built a **PyTorch Deep Learning Loan Approval Prediction** pipeline across 614 "
            "applicant records — reaching **82.1% validation accuracy**, enforcing strict train-only preprocessing to "
            "prevent data leakage, and proving via feature selection that pruning from `11 → 6` core features preserved "
            "the exact same score while simplifying the model."
        )

    # 3. SPECIFIC PROJECTS & RESEARCH
    # 3a. ZenGuard & Zenbot
    if _has_intent(
        q,
        [
            "zenguard",
            "zen guard",
            "zenbot",
            "zen bot",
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
            "### 🛡️ ZenGuard & Zenbot — Real-time AI Stress Detection & Management\n"
            "**Published at ICSAIC-2026 (NICHE, Apr 2026) · Selected for MBCET 2026 Tech Exhibition**\n\n"
            "**ZenGuard** captures why I love AI: building systems people can actually wear and rely on to catch "
            "problems before they escalate. Our paper was published in the **ICSAIC-2026 (NICHE)** conference "
            "proceedings and selected for showcase at the **MBCET 2026 Tech Exhibition**.\n\n"
            "**How it works end-to-end:**\n"
            "1. **Wearable Sensing:** An **Arduino** rig continuously tracks heart rate, Electrodermal Activity (EDA), body temperature, and motion.\n"
            "2. **Real-Time ML Prediction:** Sensor streams feed a Python **Random Forest** classifier to flag elevated stress in real time.\n"
            "3. **Mobile App & Zenbot GenAI Companion:** Live vitals sync through **Firebase** to a **Flutter** app, upgraded with **Zenbot** (powered by **Gemini API** with auto-fallback) offering 3-pillar relief — physiological breath resets, cognitive reframing, and somatic actions — in text & voice modes.\n\n"
            "🛠️ **Stack:** `Arduino` · `Python` · `Random Forest` · `Flutter` · `Firebase` · `IoT` · `Gemini API` · `Streamlit`"
        )

    # 3b. FootLink
    if _has_intent(q, ["footlink", "foot link", "football", "soccer", "transfer", "market", "player", "scout", "moneyball"]):
        return (
            "### ⚽ FootLink — AI Football Transfer Intelligence System\n"
            "**24,000+ Players · 65 Leagues · `<15ms` Search · Random Forest `R² = 0.8947`**\n\n"
            "**FootLink** brings data-driven scouting to club recruitment — turning raw player performance stats into fast, actionable decisions:\n\n"
            "• **Scale & Speed:** Indexes **24,000+ players across 65 leagues** with sub-`15ms` interactive search.\n"
            "• **Fair Market Valuation:** Ensemble **Random Forest** regression achieving **`R² = 0.8947`** to spot undervalued 'Moneyball' bargains.\n"
            "• **Tactical Replacement Finder:** Uses **Cosine Similarity** across statistical profiles to recommend like-for-like replacements.\n"
            "• **Visual Web Portal:** Built with **Python**, **Flask**, **Scikit-learn**, **Pandas**, and **Chart.js**.\n\n"
            "🛠️ **Stack:** `Python` · `Flask` · `Random Forest` · `Scikit-learn` · `Pandas` · `Chart.js` · `HTML/CSS`"
        )

    # 3c. Genei
    if _has_intent(
        q,
        ["genei", "jarvis", "voice", "voice assistant", "deepseek", "cognitive", "document tutor", "desktop automation", "spotify"],
    ):
        return (
            "### ⚡ Genei — Autonomous AI Voice Assistant & Cognitive Reasoning Engine\n\n"
            "**Genei** is an executive desktop AI assistant designed to pair deep reasoning with grounded study workflows and native OS automation:\n\n"
            "• **Dual Reasoning Core:** Combines **DeepSeek-R1 (OpenRouter)** and **Google Gemini API** with Wikipedia + Gemini knowledge synthesis.\n"
            "• **Multi-Session Memory Hub:** ChatGPT-style conversation hub with dynamic auto-titling.\n"
            "• **Grounded Document Tutor (PDF RAG):** Ingests multi-page PDFs via **PyPDF** for grounded Q&A and audio-assisted masterclasses.\n"
            "• **Studio Neural Voice & Desktop Control:** Zero-latency **Edge Neural TTS** plus native **Windows APIs** for Spotify controls, app launchers, and scheduled Action Center alerts.\n\n"
            "🛠️ **Stack:** `Python` · `Streamlit` · `DeepSeek-R1` · `Gemini API` · `PyPDF` · `Edge Neural TTS` · `Windows APIs`"
        )

    # 3d. Wildlife Sanctuary Tour Guide Vehicle / YOLO Seminar
    if _has_intent(
        q,
        ["ecoranger", "eco ranger", "wildlife", "sanctuary", "tour guide", "vehicle", "rover", "yolo", "yolov8", "raspberry", "animal", "seminar"],
    ):
        return (
            "### 🚙 Autonomous Wildlife Sanctuary Tour Guide Vehicle\n\n"
            "A semi-autonomous robotic guide rover engineered to identify wildlife in real time and enrich ecotourism with live voice narration:\n\n"
            "• **Edge Computer Vision:** Runs **YOLOv8** and **OpenCV** directly on a **Raspberry Pi** to recognize animals on the move.\n"
            "• **Voice-Assisted Narration:** Automatically delivers species facts via **TTS** the moment an animal enters view.\n"
            "• **Deep Technical Foundation:** Paired with my 26-page academic seminar report, *'YOLO and Its Versions'*, examining real-time CNN/YOLO architectural evolution and speed-vs-accuracy trade-offs.\n\n"
            "🛠️ **Stack:** `YOLOv8` · `Python` · `OpenCV` · `Raspberry Pi` · `IoT` · `TTS`"
        )

    # 3e. Star City Auto / Athena AI / Aloch (Accurate when explicitly asked, without front-page hyping)
    if _has_intent(
        q,
        ["star city", "athena", "athena ai", "aloch", "internship", "intern", "dubai", "quotation", "sap", "spare parts"],
    ):
        return (
            "### 🏢 Junior Data Analyst Intern — Star City Auto Spare Parts Trading L.L.C\n"
            "**Aug 2026 · 1 month**\n\n"
            "During my 1-month data analytics internship with **Star City Auto Spare Parts Trading L.L.C**, I focused on "
            "operational analytics and internal quotation automation:\n\n"
            "• **Quotation Optimization Engine & Athena AI:** Built an internal quotation engine and AI copilot using Python, Streamlit, Pandas, NumPy, ReportLab, Web Speech API (TTS), and CSS3 Glassmorphism — dramatically cutting manual quotation turnaround with deterministic optimization and instant PDF quotes.\n"
            "• **Operational Reporting:** Supported business analytics and Excel-based operational reporting across offices.\n"
            "• **Enterprise Workflow Exposure:** Gained working exposure to SAP-based order flow and supplier portals.\n\n"
            "🛠️ **Tech Stack:** `Python` · `Streamlit` · `Pandas` · `NumPy` · `ReportLab` · `Web Speech API (TTS)` · `CSS3 Glassmorphism` · `SAP`"
        )

    # 3f. General Experience
    if _has_intent(q, ["experience", "work experience", "career", "journey", "work history", "job", "roles"]):
        return (
            "### 💼 Professional Experience & Training\n\n"
            "1. **🏛️ Graduate Apprentice — Software Group (AI)** *(Current)*  \n"
            "   **KELTRON — IT Business Group (ITBG), Thiruvananthapuram** · `18 Nov 2026 – 17 Nov 2027 (Present)`  \n"
            "   One-year Graduate Apprenticeship (B.Tech CSE) under the Apprentices (Amendment) Act, 1973 in SWG (AI), supporting applied AI and software engineering design, development, and testing workflows.\n\n"
            "2. **🏅 Advanced Course in Data Science (200 Hours, Grade: A+)**  \n"
            "   **ASAP Kerala × IISER Thiruvananthapuram** · `27 May 2026 – 17 Oct 2026` (`Cert No: ASAP-IISER/DS-26014`)  \n"
            "   Intensive Data Science certification culminating in a PyTorch Deep Learning capstone (`82.1%` validation accuracy).\n\n"
            "3. **📊 Junior Data Analyst Intern**  \n"
            "   **Star City Auto Spare Parts Trading L.L.C** · `Aug 2026 – 1 month`  \n"
            "   Built an Automotive Quotation Optimization Engine & In-House AI Copilot (*Athena AI*), supported Excel-based analytics reporting, and gained exposure to SAP order flows."
        )

    # 4. GENERAL PROJECTS OVERVIEW (Strictly public resume builds — no internal KELTRON projects)
    if _has_intent(q, ["project", "projects", "portfolio", "built", "build", "worked on", "creations", "applications"]):
        return (
            "### 🚀 Featured Engineering Projects\n\n"
            "I love projects where AI steps off the screen and becomes something people can wear, drive, or rely on:\n\n"
            "1. **🛡️ ZenGuard & Zenbot** — Wearable real-time AI stress detection (`Arduino`, `Random Forest`, `Flutter`, `Firebase`, `Gemini API`). *Published at ICSAIC-2026 & MBCET 2026 Tech Exhibition.*\n"
            "2. **⚡ Genei** — Executive AI voice assistant & cognitive reasoning engine (`DeepSeek-R1`, `Gemini API`, `PyPDF` Document Tutor, `Edge Neural TTS`, `Windows APIs`).\n"
            "3. **⚽ FootLink** — Football transfer intelligence platform indexing **24,000+ players across 65 leagues** (`<15ms` search, Random Forest `R² = 0.8947`, Cosine Similarity replacement finder).\n"
            "4. **🚙 Autonomous Wildlife Sanctuary Tour Guide Vehicle** — Semi-autonomous `Raspberry Pi` rover running real-time `YOLOv8` & `OpenCV` animal detection with live voice narration.\n\n"
            "Pick any project from the dropdown or switch to the **🚀 Projects** tab to explore the full architecture!"
        )

    # 5. SKILLS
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
            "### 🛠️ Technical Toolbelt\n\n"
            "• **AI, Data & Fundamentals:** Machine Learning, Deep Learning, Data Science, Generative AI (LLMs & RAG), Computer Vision (YOLOv8), SQL, Data Structures, OOP Concepts, Excel & Business Analytics\n"
            "• **Programming Languages:** Python, Java, C\n"
            "• **Web & App:** Streamlit, Flask, HTML/CSS, JavaScript (React), Flutter\n"
            "• **Databases:** MySQL, MongoDB\n"
            "• **Hardware & Creative:** IoT Interfacing (Arduino, Raspberry Pi), GUI Development, 2D Animation\n"
            "• **Soft Skills:** Teamwork, Problem-Solving, Adaptability"
        )

    # 6. EDUCATION & CREDENTIALS
    if _has_intent(
        q,
        ["education", "college", "degree", "university", "mbcet", "school", "cgpa", "btech", "b.tech", "study", "studied", "academics", "marks", "grades", "graduate"],
    ):
        return (
            "### 🎓 Education, Credentials & Recognition\n\n"
            "• **B.Tech — CSE (Artificial Intelligence)** (`2022 – 2026`)  \n"
            "  *Mar Baselios College of Engineering and Technology (Autonomous), Thiruvananthapuram* · **CGPA: 6.58**  \n"
            "  Recognized for academic achievement; published ZenGuard at **ICSAIC-2026 (NICHE)** and authored a 26-page seminar on *YOLO and Its Versions*.\n\n"
            "• **Advanced Course in Data Science (200 Hours)** (`May 2026 – Oct 2026`)  \n"
            "  *ASAP Kerala × IISER Thiruvananthapuram* · **Grade: A+** (`Cert No: ASAP-IISER/DS-26014`)\n\n"
            "• **12th Standard (CBSE) — 2022** · *Dr GR Public School, Neyyattinkara* · **CGPA: 7.12**\n"
            "• **10th Standard (CBSE) — 2020** · *Dr GR Public School, Neyyattinkara* · **CGPA: 8.08**"
        )

    # 7. RESUME
    if _has_intent(q, ["resume", "cv", "download", "pdf", "file", "document"]):
        return (
            "### 📄 Official Resume\n\n"
            "You can view and download my latest resume (`Lohith_Sankar_S_Resume.pdf`) right here:\n\n"
            "• Click **Download Official Resume (PDF)** in the left panel or hero header for an instant copy.\n"
            "• Open the **📄 Resume** tab above to preview the full formatted A4 page directly in-app.\n\n"
            "It reflects my current **KELTRON SWG (AI)** apprenticeship (`18 Nov 2026 – 17 Nov 2027`), "
            "**ASAP Kerala × IISER TVM A+ Data Science** certification, published research, projects, and academics."
        )

    # 8. COMBINED HOBBIES & CONTACT OR INDIVIDUAL
    has_hobby = _has_intent(
        q,
        ["hobby", "hobbies", "interest", "interests", "sketch", "sketching", "sing", "singing", "cook", "cooking", "gaming", "game", "languages known", "free time", "outside work", "beyond coding"],
    )
    has_contact = _has_intent(
        q,
        ["contact", "email", "phone", "number", "reach", "call", "message", "github", "linkedin", "hire", "talk", "touch", "location", "connect"],
    )

    if has_hobby and has_contact:
        return (
            "### 🎨 Beyond Coding & How to Reach Me\n\n"
            "**When I step away from the keyboard:**  \n"
            "• **✏️ Pencil Sketching** · **🎙️ Singing** · **🎮 Gaming** · **🍳 Cooking** · **🔬 AI Researching**  \n"
            "• **🗣️ Languages:** Malayalam (native), English (fluent), Hindi (conversational)\n\n"
            "**Let's connect:**  \n"
            "• **Email:** [crlohithsankar@gmail.com](mailto:crlohithsankar@gmail.com)  \n"
            "• **Phone:** `+91 8547111656`  \n"
            "• **LinkedIn:** [linkedin.com/in/lohith-sankar-s](https://linkedin.com/in/lohith-sankar-s-676043285)  \n"
            "• **GitHub:** [github.com/Loh2004](https://github.com/Loh2004)  \n"
            "• **Location:** Thiruvananthapuram, Kerala, India"
        )

    if has_contact:
        return (
            "### 📫 Let's Connect!\n\n"
            "Always up for a conversation about AI, data, or the next interesting problem worth solving:\n\n"
            "• **Email:** [crlohithsankar@gmail.com](mailto:crlohithsankar@gmail.com)\n"
            "• **Phone:** `+91 8547111656`\n"
            "• **LinkedIn:** [linkedin.com/in/lohith-sankar-s](https://linkedin.com/in/lohith-sankar-s-676043285)\n"
            "• **GitHub:** [github.com/Loh2004](https://github.com/Loh2004)\n"
            "• **Based in:** Thiruvananthapuram, Kerala, India"
        )

    if has_hobby:
        return (
            "### 🎨 Beyond the Keyboard\n\n"
            "Outside AI and software engineering, here's what keeps me grounded and creative:\n\n"
            "• **✏️ Pencil Sketching:** Slowing down to capture portraits and detail on paper.\n"
            "• **🎙️ Singing:** Exploring melodies and unwinding with music.\n"
            "• **🎮 Gaming:** Diving into story-driven and tactical games.\n"
            "• **🍳 Cooking:** Trying out new recipes and iterating until the flavors click.\n"
            "• **🔬 Researching:** Following new AI papers and practical engineering ideas.\n\n"
            "🗣️ **Languages:** Malayalam (native), English (fluent), and Hindi."
        )

    # 9. SELF INTRODUCTION / BIO / PHILOSOPHY
    if _has_intent(
        q,
        ["who is lohith", "who are you", "about yourself", "tell me about yourself", "introduce yourself", "about you", "bio", "summary", "background", "who are u", "philosophy", "story"],
    ):
        return (
            "### 👋 Hey, I'm Lohith Sankar S\n\n"
            "I'm someone who likes figuring out how things work — and then building something useful with that understanding.\n\n"
            "🎓 I'm a **B.Tech Computer Science & Engineering (AI)** graduate from **MBCET, Thiruvananthapuram** (`2022–2026`). "
            "Along the way, I found myself pulled toward projects where AI meets the real world — not just models on a screen, "
            "but systems people can actually wear (**ZenGuard**, published at ICSAIC-2026), drive (an autonomous **YOLOv8** wildlife tour guide rover), "
            "or rely on (**Genei** voice assistant & **FootLink** scouting engine).\n\n"
            "🏛️ Right now, I'm serving as a **Graduate Apprentice in KELTRON's Software Group (AI)** (`18 Nov 2026 – 17 Nov 2027`), "
            "after earning an **A+ grade** in the 200-hour **Advanced Course in Data Science** from **ASAP Kerala & IISER Thiruvananthapuram**.\n\n"
            "What I care about isn't just knowing machine learning — it's using it where it actually matters: catching a problem "
            "before it becomes one, saving someone time, or making a system a little smarter than it was yesterday."
        )

    # 10. GREETINGS
    if _has_intent(
        q,
        ["hi", "hello", "hey", "good morning", "good afternoon", "good evening", "greetings", "sup", "wassup", "howdy", "namaste"],
    ):
        return (
            "Hey there — welcome in! 👋\n\n"
            "I'm **Lohith's interactive portfolio twin**. I'm a B.Tech CSE (AI) graduate serving in "
            "**KELTRON's Software Group (AI)** with an **A+ Data Science certification** from "
            "**ASAP Kerala × IISER Thiruvananthapuram**.\n\n"
            "Pick any topic from the **Quick Inquiry Dropdown** above or ask me directly about my work at KELTRON, "
            "my IISER Data Science A+ capstone, **ZenGuard**, **Genei**, **FootLink**, or my engineering toolbelt!"
        )

    # 11. GRACEFUL FALLBACK
    return (
        "Thanks for asking! 😊 I stay strictly grounded in Lohith's verified resume and public highlights so every answer is accurate.\n\n"
        "You can select a question from the **⚡ Inquire via Quick Dropdown** above, or ask me about:\n"
        "• My current role in **KELTRON's Software Group (AI)** (`18 Nov 2026 – 17 Nov 2027`)\n"
        "• My **ASAP Kerala × IISER TVM Data Science (200 hrs, A+)** certification & PyTorch capstone\n"
        "• My published research (**ZenGuard & Zenbot**) and builds (**Genei**, **FootLink**, **Wildlife Tour Rover**)\n"
        "• My **technical skills**, **education**, **hobbies**, or **contact details**"
    )


def get_followup_suggestions(last_query: str) -> List[str]:
    """Returns 3 crisp contextual follow-ups without spotlighting prior short internships."""
    q = (last_query or "").lower()
    if _has_intent(q, ["keltron", "swg", "apprentice", "experience", "work"]):
        return [
            "IISER Data Science A+",
            "Walk me through ZenGuard",
            "Core tech stack",
        ]
    if _has_intent(q, ["iiser", "asap", "certificate", "data science", "pytorch"]):
        return [
            "Role at KELTRON SWG (AI)",
            "Tell me about FootLink",
            "How does Genei AI work?",
        ]
    if _has_intent(q, ["zenguard", "zenbot", "genei", "footlink", "wildlife", "ecoranger", "project"]):
        return [
            "Role at KELTRON SWG (AI)",
            "IISER Data Science A+",
            "Core tech stack",
        ]
    if _has_intent(q, ["contact", "resume", "cv", "hire"]):
        return [
            "Who is Lohith?",
            "Role at KELTRON SWG (AI)",
            "Walk me through ZenGuard",
        ]
    return [
        "Role at KELTRON SWG (AI)",
        "IISER Data Science A+",
        "Walk me through ZenGuard",
    ]
