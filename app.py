"""
Lohith Sankar S — AI & Software Engineer Portfolio & Interactive Digital Twin
Refined Midnight Blue & Sky Cyan Humane UI (with Ice Daylight Light Mode)
Grounded 100% in the latest official resume: Lohith_Sankar_S_Resume.pdf
"""

import base64
from collections import deque
from io import BytesIO
from pathlib import Path
from PIL import Image
import streamlit as st

from resume_data import PROFILE_DATA, get_rule_based_answer, get_followup_suggestions

# ------------------------------------------------------------------
# PAGE CONFIGURATION
# ------------------------------------------------------------------
st.set_page_config(
    page_title="Lohith Sankar S | AI & Software Engineer Portfolio",
    page_icon="👨‍💻",
    layout="wide",
    initial_sidebar_state="collapsed",
)

BASE_DIR = Path(__file__).resolve().parent


@st.cache_data(show_spinner=False)
def _load_b64(candidates: tuple[str, ...]) -> tuple[str, str]:
    """Loads the first existing asset as (base64_str, path_str)."""
    for rel in candidates:
        p = BASE_DIR / rel
        if p.exists() and p.is_file():
            return base64.b64encode(p.read_bytes()).decode("utf-8"), str(p)
    return "", ""


@st.cache_data(show_spinner=False)
def _load_resume_bytes() -> tuple[bytes, str, str]:
    """Loads the latest local official resume PDF as (bytes, base64, filename)."""
    candidates = [
        "Lohith_Sankar_S_Resume.pdf",
        "Lohith_CS(AI)_Resume_.pdf",
        "resume.pdf",
        "static/Lohith_Sankar_S_Resume.pdf",
        "static/resume.pdf",
    ]
    for rel in candidates:
        p = BASE_DIR / rel
        if p.exists() and p.is_file():
            data = p.read_bytes()
            return data, base64.b64encode(data).decode("utf-8"), p.name
    for pdf in sorted(BASE_DIR.glob("*.pdf")):
        if pdf.is_file():
            data = pdf.read_bytes()
            return data, base64.b64encode(data).decode("utf-8"), pdf.name
    return b"", "", "Lohith_Sankar_S_Resume.pdf"


def _svg_data_uri(svg_markup: str) -> str:
    """Encodes an SVG string as a base64 img data URI so Streamlit HTML sanitization never strips it."""
    b64 = base64.b64encode(svg_markup.strip().encode("utf-8")).decode("utf-8")
    return f"data:image/svg+xml;base64,{b64}"


@st.cache_data(show_spinner=False)
def _load_clean_icon_b64(
    candidates: tuple[str, ...],
    clear_inner_white: bool = False,
    size: int = 64,
) -> str:
    """Loads a local logo image, removes its outer white JPEG backdrop cleanly via flood-fill, and returns PNG base64."""
    for rel in candidates:
        p = BASE_DIR / rel
        if not (p.exists() and p.is_file()):
            continue
        im = Image.open(p).convert("RGBA")
        w, h = im.size
        px = im.load()

        # Edge-connected flood-fill strips outer white/gray backdrop while preserving interior whites (e.g. phone handset)
        visited = [[False] * w for _ in range(h)]
        q: deque[tuple[int, int]] = deque()
        for x in range(w):
            q.append((x, 0))
            q.append((x, h - 1))
        for y in range(h):
            q.append((0, y))
            q.append((w - 1, y))

        def is_bg(r: int, g: int, b: int) -> bool:
            return (r > 215 and g > 215 and b > 215) or (
                abs(r - g) < 12 and abs(g - b) < 12 and r > 185
            )

        while q:
            x, y = q.popleft()
            if not (0 <= x < w and 0 <= y < h) or visited[y][x]:
                continue
            r, g, b, a = px[x, y]
            if is_bg(r, g, b):
                visited[y][x] = True
                px[x, y] = (r, g, b, 0)
                for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if 0 <= nx < w and 0 <= ny < h and not visited[ny][nx]:
                        q.append((nx, ny))

        if clear_inner_white:
            for y in range(h):
                for x in range(w):
                    r, g, b, a = px[x, y]
                    if a > 0 and r > 235 and g > 235 and b > 235:
                        px[x, y] = (r, g, b, 0)

        # Remove 1px bright anti-aliasing fringe against transparent pixels
        orig = im.copy().load()
        for y in range(1, h - 1):
            for x in range(1, w - 1):
                r, g, b, a = orig[x, y]
                if a > 0 and r > 200 and g > 200 and b > 200:
                    if any(
                        orig[nx, ny][3] == 0
                        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))
                    ):
                        px[x, y] = (r, g, b, 0)

        bbox = im.getbbox()
        if bbox:
            im = im.crop(bbox)
        pad = 4
        im.thumbnail((size - 2 * pad, size - 2 * pad), Image.Resampling.LANCZOS)
        canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        canvas.paste(im, ((size - im.width) // 2, (size - im.height) // 2), im)
        buf = BytesIO()
        canvas.save(buf, format="PNG")
        return base64.b64encode(buf.getvalue()).decode("utf-8")
    return ""


profile_b64, profile_path = _load_b64(("profile image.png", "profile.png", "profile.jpg"))
header_b64, _ = _load_b64(("headerimg.png", "assets/header_bg.jpg", "header_bg.jpg"))
github_light_b64, _ = _load_b64(("github.png", "Logos/github.png"))
github_dark_b64, _ = _load_b64(("github_clean.png", "Logos/github_clean.png", "github.png"))
linkedin_b64, _ = _load_b64(("linedin.png", "linkedin.png", "Logos/linedin.png"))
gmail_icon_b64 = _load_clean_icon_b64(("gmai.jpg", "gmail.jpg", "gmail.png", "gmai.png"), clear_inner_white=False)
phone_icon_b64 = _load_clean_icon_b64(("phone.jpeg", "phone.jpg", "phone.png"), clear_inner_white=False)
location_icon_b64 = _load_clean_icon_b64(("location.jpeg", "location.jpg", "location.png"), clear_inner_white=True)
resume_preview_b64, _ = _load_b64(("resume_preview.png",))
@st.cache_data(show_spinner=False)
def _load_resume_hotspots(pdf_name: str) -> list[dict]:
    """Extracts exact percentage link hotspots from the resume PDF (with verified fallback coordinates)."""
    fallback = [
        {"uri": "tel:+918547111656", "title": "Call +91 8547111656", "left": 14.0, "top": 7.8, "width": 12.8, "height": 1.7, "external": False},
        {"uri": "mailto:crlohithsankar@gmail.com", "title": "Email crlohithsankar@gmail.com", "left": 28.0, "top": 7.8, "width": 19.1, "height": 1.7, "external": False},
        {"uri": "https://www.linkedin.com/in/lohith-sankar-s-676043285", "title": "Open LinkedIn Profile", "left": 48.3, "top": 7.8, "width": 21.4, "height": 1.7, "external": True},
        {"uri": "https://github.com/Loh2004", "title": "Open GitHub Profile", "left": 70.9, "top": 7.8, "width": 15.2, "height": 1.7, "external": True},
        {"uri": "https://lohithportfoliobotai.streamlit.app/", "title": "Open Live AI Portfolio", "left": 49.0, "top": 9.25, "width": 22.4, "height": 1.75, "external": True},
    ]
    p = BASE_DIR / pdf_name
    if not p.exists():
        return fallback
    try:
        from pypdf import PdfReader

        reader = PdfReader(str(p))
        if not reader.pages:
            return fallback
        page = reader.pages[0]
        w = float(page.mediabox.width)
        h = float(page.mediabox.height)
        items = []
        for ann in page.annotations or []:
            obj = ann.get_object()
            uri = (obj.get("/A") or {}).get("/URI")
            rect = obj.get("/Rect")
            if not uri or not rect:
                continue
            x1, y1, x2, y2 = [float(v) for v in rect]
            label = uri
            if "linkedin.com" in uri:
                label = "Open LinkedIn Profile"
            elif "github.com" in uri:
                label = "Open GitHub Profile"
            elif uri.startswith("mailto:"):
                label = f"Email {uri.replace('mailto:', '')}"
            elif uri.startswith("tel:"):
                label = f"Call {uri.replace('tel:', '')}"
            elif "streamlit.app" in uri:
                label = "Open Live AI Portfolio"
            items.append(
                {
                    "uri": str(uri),
                    "title": label,
                    "left": max(0.0, (x1 / w) * 100 - 0.25),
                    "top": max(0.0, ((h - y2) / h) * 100 - 0.20),
                    "width": ((x2 - x1) / w) * 100 + 0.50,
                    "height": ((y2 - y1) / h) * 100 + 0.40,
                    "external": str(uri).startswith("http"),
                }
            )
        return items or fallback
    except Exception:
        return fallback


resume_bytes, resume_b64, resume_filename = _load_resume_bytes()
resume_hotspots = _load_resume_hotspots(resume_filename)

# ------------------------------------------------------------------
# SESSION STATE
# ------------------------------------------------------------------
NAV_TABS = [
    ("twin", "💬 Digital Twin"),
    ("journey", "🧭 Journey"),
    ("projects", "🚀 Projects"),
    ("skills", "🛠️ Skills"),
    ("resume", "📄 Resume"),
]

if "active_tab" not in st.session_state:
    st.session_state.active_tab = "twin"
if "theme_mode" not in st.session_state:
    st.session_state.theme_mode = "dark"
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "project_filter" not in st.session_state:
    st.session_state.project_filter = "All"


def _ask_twin(prompt: str, switch_to_twin: bool = False) -> None:
    """Appends a user prompt and grounded assistant reply cleanly."""
    clean = prompt.strip()
    if not clean:
        return
    st.session_state.chat_history.append({"role": "user", "content": clean})
    st.session_state.chat_history.append(
        {"role": "assistant", "content": get_rule_based_answer(clean)}
    )
    if switch_to_twin:
        st.session_state.active_tab = "twin"


# ------------------------------------------------------------------
# MIDNIGHT BLUE (DEFAULT) & ICE DAYLIGHT (LIGHT) DESIGN TOKENS
# ------------------------------------------------------------------
is_dark = st.session_state.theme_mode == "dark"

if is_dark:
    T = {
        "bg": "#070b14",
        "bg_grad": (
            "radial-gradient(ellipse 75% 45% at 80% -8%, rgba(56, 189, 248, 0.11), transparent 60%), "
            "radial-gradient(ellipse 65% 45% at 12% 12%, rgba(99, 102, 241, 0.10), transparent 58%), "
            "#070b14"
        ),
        "surface": "#0c1322",
        "surface_2": "#101a30",
        "surface_card": "#0d1527",
        "border": "#1a2946",
        "border_bright": "#27406b",
        "border_hover": "#38bdf8",
        "text": "#f8fafc",
        "text_body": "#dce6f5",
        "muted": "#94a3b8",
        "sky": "#38bdf8",
        "sky_soft": "rgba(56, 189, 248, 0.13)",
        "cobalt": "#3b82f6",
        "indigo": "#818cf8",
        "violet": "#c084fc",
        "violet_soft": "rgba(192, 132, 252, 0.13)",
        "emerald": "#34d399",
        "emerald_soft": "rgba(16, 185, 129, 0.12)",
        "amber": "#fbbf24",
        "amber_soft": "rgba(251, 191, 36, 0.12)",
        "shadow": "0 14px 38px rgba(0, 0, 0, 0.50)",
        "hero_overlay": "linear-gradient(95deg, rgba(7,12,23,0.96) 0%, rgba(7,12,23,0.88) 46%, rgba(10,18,35,0.62) 74%, rgba(10,18,35,0.28) 100%)",
        "btn_bg": "#0f1a30",
        "btn_border": "#1e3358",
        "btn_hover": "#152645",
        "pill_bg": "#111e36",
        "chat_bot_bg": "#101b33",
    }
else:
    T = {
        "bg": "#eff4fb",
        "bg_grad": (
            "radial-gradient(ellipse 75% 45% at 80% -8%, rgba(56, 189, 248, 0.14), transparent 60%), "
            "radial-gradient(ellipse 65% 45% at 12% 12%, rgba(99, 102, 241, 0.10), transparent 58%), "
            "#eff4fb"
        ),
        "surface": "#ffffff",
        "surface_2": "#f1f6fd",
        "surface_card": "#ffffff",
        "border": "#d6e2f0",
        "border_bright": "#b8cde6",
        "border_hover": "#0284c7",
        "text": "#0f172a",
        "text_body": "#334155",
        "muted": "#64748b",
        "sky": "#0284c7",
        "sky_soft": "rgba(2, 132, 199, 0.10)",
        "cobalt": "#2563eb",
        "indigo": "#4f46e5",
        "violet": "#7c3aed",
        "violet_soft": "rgba(124, 58, 237, 0.10)",
        "emerald": "#059669",
        "emerald_soft": "rgba(5, 150, 105, 0.10)",
        "amber": "#d97706",
        "amber_soft": "rgba(217, 119, 6, 0.10)",
        "shadow": "0 12px 30px rgba(15, 23, 42, 0.08)",
        "hero_overlay": "linear-gradient(95deg, rgba(7,12,23,0.93) 0%, rgba(7,12,23,0.82) 46%, rgba(10,18,35,0.52) 74%, rgba(10,18,35,0.22) 100%)",
        "btn_bg": "#ffffff",
        "btn_border": "#cbd9ea",
        "btn_hover": "#e8f2fc",
        "pill_bg": "#eef4fc",
        "chat_bot_bg": "#ffffff",
    }

hero_bg_css = (
    f"url('data:image/png;base64,{header_b64}') right center / cover no-repeat"
    if header_b64
    else "linear-gradient(135deg, #070c17 0%, #172554 100%)"
)

# ------------------------------------------------------------------
# GLOBAL STYLESHEET (COLLISION-FREE, BLUE THEME, HUMANE POLISH)
# ------------------------------------------------------------------
st.markdown(
    f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&family=Caveat:wght@500;600;700&display=swap');

:root {{
    --bg: {T["bg"]};
    --surface: {T["surface"]};
    --surface-2: {T["surface_2"]};
    --surface-card: {T["surface_card"]};
    --border: {T["border"]};
    --border-bright: {T["border_bright"]};
    --border-hover: {T["border_hover"]};
    --text: {T["text"]};
    --text-body: {T["text_body"]};
    --muted: {T["muted"]};
    --sky: {T["sky"]};
    --sky-soft: {T["sky_soft"]};
    --cobalt: {T["cobalt"]};
    --indigo: {T["indigo"]};
    --violet: {T["violet"]};
    --violet-soft: {T["violet_soft"]};
    --emerald: {T["emerald"]};
    --emerald-soft: {T["emerald_soft"]};
    --amber: {T["amber"]};
    --amber-soft: {T["amber_soft"]};
    --shadow: {T["shadow"]};
}}

html, body, [class*="css"] {{
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif !important;
}}

.stApp {{
    background: {T["bg_grad"]} !important;
    color: var(--text) !important;
}}

[data-testid="stSidebar"],
[data-testid="stSidebarCollapseButton"],
[data-testid="collapsedControl"],
#MainMenu, footer {{
    display: none !important;
}}

header[data-testid="stHeader"] {{
    background: transparent !important;
    height: 0.4rem !important;
}}

.block-container {{
    padding-top: 1.2rem !important;
    padding-bottom: 3rem !important;
    padding-left: 1.6rem !important;
    padding-right: 1.6rem !important;
    max-width: 1440px !important;
}}

/* Sticky left column ONLY on wide desktops and scoped cleanly */
@media (min-width: 1120px) {{
    [data-testid="stMainBlockContainer"] > div > div > div[data-testid="stHorizontalBlock"]:first-of-type > div[data-testid="stColumn"]:first-child {{
        position: sticky;
        top: 1.1rem;
        align-self: flex-start;
    }}
}}

@keyframes fadeUp {{
    from {{ opacity: 0; transform: translateY(7px); }}
    to {{ opacity: 1; transform: translateY(0); }}
}}

@keyframes livePulse {{
    0%, 100% {{ transform: scale(1); box-shadow: 0 0 0 0 rgba(52, 211, 153, 0.55); }}
    50% {{ transform: scale(1.12); box-shadow: 0 0 0 6px rgba(52, 211, 153, 0); }}
}}

.fade-in {{
    animation: fadeUp 0.35s cubic-bezier(0.16, 1, 0.3, 1) both;
}}

/* ----------------------------------------------------------------
   LEFT SIDEBAR PROFILE PANEL (SIGNATURE MIDNIGHT BLUE + LOGOS)
   ---------------------------------------------------------------- */
.sidebar-card {{
    background: var(--surface);
    border: 1.5px solid var(--border);
    border-radius: 24px;
    padding: 22px 20px 20px 20px;
    box-shadow: var(--shadow);
}}

.brand-row {{
    display: flex;
    align-items: center;
    gap: 11px;
    margin-bottom: 18px;
}}

.brand-star {{
    width: 32px;
    height: 32px;
    flex-shrink: 0;
    filter: drop-shadow(0 0 10px rgba(56, 189, 248, 0.45));
}}

.brand-name {{
    font-size: 1.12rem;
    font-weight: 800;
    color: var(--text);
    line-height: 1.2;
}}

.brand-sub {{
    font-size: 0.76rem;
    font-weight: 600;
    color: var(--muted);
    margin-top: 2px;
    line-height: 1.25;
}}

.avatar-wrap {{
    display: flex;
    justify-content: center;
    margin: 8px 0 16px 0;
}}

.avatar-halo {{
    width: 120px;
    height: 120px;
    border-radius: 50%;
    object-fit: cover;
    display: block;
    box-shadow: 0 0 0 3px #0284c7, 0 0 26px rgba(56, 189, 248, 0.48), 0 8px 22px rgba(0, 0, 0, 0.45);
}}

.status-pill {{
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    background: var(--emerald-soft);
    border: 1.5px solid rgba(16, 185, 129, 0.45);
    border-radius: 999px;
    padding: 7px 14px;
    margin: 0 0 18px 0;
    color: var(--emerald);
    font-size: 0.78rem;
    font-weight: 700;
    text-align: center;
}}

.status-dot {{
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: var(--emerald);
    animation: livePulse 2.3s infinite ease-in-out;
    flex-shrink: 0;
}}

.sidebar-label {{
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: 0.13em;
    color: var(--muted);
    text-transform: uppercase;
    margin: 0 0 10px 2px;
}}

.connect-link {{
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 11px 14px;
    border-radius: 13px;
    margin-bottom: 9px;
    background: var(--surface-2);
    border: 1.5px solid var(--border);
    text-decoration: none !important;
    transition: all 0.2s ease;
}}

.connect-link:hover {{
    border-color: var(--border-hover);
    background: var(--sky-soft);
    transform: translateY(-1px);
}}

.connect-logo {{
    width: 22px;
    height: 22px;
    object-fit: contain;
    border-radius: 4px;
    flex-shrink: 0;
    display: block;
}}

.connect-text {{
    font-size: 0.9rem;
    font-weight: 700;
    color: var(--text);
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}}

.connect-arrow {{
    margin-left: auto;
    color: var(--sky);
    font-size: 0.9rem;
    font-weight: 800;
    flex-shrink: 0;
}}

.sidebar-divider {{
    height: 1px;
    background: var(--border);
    margin: 16px 0;
}}

.contact-stack {{
    display: flex;
    flex-direction: column;
    gap: 10px;
}}

.contact-row {{
    display: flex;
    align-items: center;
    gap: 11px;
    text-decoration: none !important;
    padding: 6px 4px;
    border-radius: 10px;
    transition: background 0.18s ease;
}}

.contact-row:hover {{
    background: var(--sky-soft);
}}

.contact-badge {{
    width: 38px;
    height: 38px;
    border-radius: 11px;
    background: var(--surface-2);
    border: 1px solid var(--border-bright);
    color: var(--sky);
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    padding: 5px;
}}

.contact-logo-img {{
    width: 24px;
    height: 24px;
    object-fit: contain;
    display: block;
}}

.contact-meta {{
    display: flex;
    flex-direction: column;
    min-width: 0;
}}

.contact-k {{
    font-size: 0.7rem;
    color: var(--muted);
    font-weight: 600;
    line-height: 1.2;
}}

.contact-v {{
    font-size: 0.83rem;
    font-weight: 700;
    color: var(--text);
    line-height: 1.3;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
}}

.contact-v.accent {{
    color: var(--sky);
}}

.script-footer {{
    font-family: 'Caveat', cursive !important;
    font-size: 1.5rem;
    color: var(--muted);
    text-align: center;
    margin-top: 16px;
    line-height: 1.1;
}}

.script-bar {{
    width: 62px;
    height: 2px;
    background: linear-gradient(90deg, transparent, var(--sky), transparent);
    margin: 4px auto 0 auto;
    border-radius: 2px;
}}

/* ----------------------------------------------------------------
   HERO BANNER (FLEX SPLIT — ZERO COLLISION GUARANTEED)
   ---------------------------------------------------------------- */
.hero-banner {{
    background: {T["hero_overlay"]}, {hero_bg_css};
    border: 1.5px solid var(--border);
    border-radius: 24px;
    padding: 28px 32px;
    margin-bottom: 18px;
    box-shadow: var(--shadow);
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    gap: 24px;
}}

.hero-left {{
    flex: 1 1 auto;
    min-width: 0;
    max-width: 600px;
}}

.hero-right {{
    flex: 0 0 auto;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: flex-end;
    padding-left: 12px;
}}

.hero-eyebrow {{
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.74rem;
    font-weight: 700;
    letter-spacing: 0.13em;
    text-transform: uppercase;
    color: #93c5fd;
    margin-bottom: 8px;
}}

.hero-title {{
    font-size: clamp(2rem, 3.2vw, 2.75rem);
    font-weight: 800;
    color: #38bdf8;
    line-height: 1.12;
    letter-spacing: -0.02em;
    margin: 0 0 8px 0;
}}

.hero-title span {{
    color: #c084fc;
}}

.hero-sub {{
    font-size: 1rem;
    font-weight: 600;
    color: #f8fafc;
    line-height: 1.48;
    margin: 0 0 12px 0;
}}

.hero-sub strong {{
    color: #7dd3fc;
}}

.hero-chips {{
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-bottom: 16px;
}}

.hero-chip {{
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 5px 12px;
    border-radius: 999px;
    background: rgba(12, 19, 34, 0.78);
    border: 1px solid rgba(56, 189, 248, 0.35);
    color: #e0f2fe;
    font-size: 0.78rem;
    font-weight: 600;
    backdrop-filter: blur(6px);
}}

.hero-chip.emerald {{
    border-color: rgba(52, 211, 153, 0.45);
    color: #a7f3d0;
}}

.hero-chip.violet {{
    border-color: rgba(192, 132, 252, 0.45);
    color: #e9d5ff;
}}

.hero-actions {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 14px;
}}

.hero-dl-pill {{
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: linear-gradient(135deg, #0284c7 0%, #2563eb 55%, #4f46e5 100%);
    border: 1.5px solid #38bdf8;
    color: #ffffff !important;
    border-radius: 999px;
    padding: 9px 18px;
    font-size: 0.86rem;
    font-weight: 800;
    text-decoration: none !important;
    box-shadow: 0 6px 22px rgba(56, 189, 248, 0.35);
    transition: all 0.2s ease;
}}

.hero-dl-pill:hover {{
    transform: translateY(-2px);
    border-color: #bae6fd;
    box-shadow: 0 8px 28px rgba(56, 189, 248, 0.55);
}}

.hero-college {{
    font-size: 0.82rem;
    color: #cbd5e1;
    font-weight: 500;
}}

.hero-script {{
    font-family: 'Caveat', cursive !important;
    font-size: 2rem;
    font-weight: 700;
    color: #ffffff;
    text-shadow: 0 3px 16px rgba(0, 0, 0, 0.88);
    line-height: 1.05;
    text-align: center;
    transform: rotate(-3deg);
    white-space: nowrap;
}}

.hero-script-line {{
    width: 66px;
    height: 2px;
    background: rgba(255, 255, 255, 0.9);
    margin: 4px auto 0 auto;
    border-radius: 2px;
}}

/* ----------------------------------------------------------------
   4 METRIC CARDS (COLLISION-PROOF GRID)
   ---------------------------------------------------------------- */
.metric-grid {{
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 14px;
    margin-bottom: 18px;
}}

@media (max-width: 1080px) {{
    .metric-grid {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
}}

@media (max-width: 780px) {{
    .hero-banner {{ flex-direction: column; align-items: flex-start; padding: 22px 20px; }}
    .hero-right {{ align-self: flex-end; padding-left: 0; }}
}}

.metric-card {{
    background: var(--surface-card);
    border: 1.5px solid var(--border);
    border-radius: 18px;
    padding: 16px 16px 14px 16px;
    transition: all 0.2s ease;
    min-width: 0;
}}

.metric-card:hover {{
    border-color: var(--border-hover);
    transform: translateY(-2px);
    box-shadow: 0 8px 24px rgba(56, 189, 248, 0.16);
}}

.metric-top {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    margin-bottom: 12px;
}}

.metric-icon {{
    width: 40px;
    height: 40px;
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.15rem;
    flex-shrink: 0;
}}

.mi-blue {{ background: linear-gradient(135deg, #0284c7, #3b82f6); color: #fff; }}
.mi-emerald {{ background: linear-gradient(135deg, #059669, #10b981); color: #fff; }}
.mi-indigo {{ background: linear-gradient(135deg, #4f46e5, #818cf8); color: #fff; }}
.mi-violet {{ background: linear-gradient(135deg, #7c3aed, #c084fc); color: #fff; }}

.metric-val {{
    font-size: clamp(1.1rem, 1.5vw, 1.45rem);
    font-weight: 800;
    line-height: 1.05;
    text-align: right;
    white-space: nowrap;
}}

.mv-blue {{ color: var(--sky); }}
.mv-emerald {{ color: var(--emerald); }}
.mv-indigo {{ color: var(--indigo); }}
.mv-violet {{ color: var(--violet); }}

.metric-title {{
    font-size: 0.78rem;
    font-weight: 800;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    color: var(--text);
    margin-bottom: 3px;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}}

.metric-sub {{
    font-size: 0.76rem;
    color: var(--muted);
    line-height: 1.35;
}}

/* ----------------------------------------------------------------
   SECTIONS, TIMELINE & CONTENT CARDS
   ---------------------------------------------------------------- */
.section-head {{
    margin: 4px 0 14px 0;
}}

.section-kicker {{
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 0.13em;
    text-transform: uppercase;
    color: var(--sky);
    margin-bottom: 4px;
}}

.section-title {{
    font-size: 1.45rem;
    font-weight: 800;
    color: var(--text);
    margin: 0 0 4px 0;
    line-height: 1.25;
}}

.section-desc {{
    font-size: 0.9rem;
    color: var(--muted);
    margin: 0;
    line-height: 1.55;
}}

.panel-card {{
    background: var(--surface);
    border: 1.5px solid var(--border);
    border-radius: 20px;
    padding: 22px 24px;
    margin-bottom: 16px;
    box-shadow: var(--shadow);
    transition: border-color 0.2s ease;
}}

.panel-card:hover {{
    border-color: var(--border-bright);
}}

/* Digital Twin Intro Bubble */
.twin-card {{
    background: var(--surface);
    border: 1.5px solid var(--border);
    border-radius: 20px;
    padding: 20px 24px;
    margin-bottom: 16px;
    box-shadow: var(--shadow);
}}

.twin-head {{
    display: flex;
    align-items: center;
    gap: 14px;
    margin-bottom: 10px;
}}

.twin-av {{
    width: 44px;
    height: 44px;
    border-radius: 50%;
    object-fit: cover;
    border: 2px solid var(--sky);
    flex-shrink: 0;
}}

.twin-title {{
    font-size: 1.06rem;
    font-weight: 800;
    color: var(--text);
    line-height: 1.3;
}}

.twin-title span {{
    color: var(--sky);
}}

.twin-sub {{
    font-size: 0.78rem;
    color: var(--muted);
    margin-top: 2px;
}}

.twin-body {{
    font-size: 0.93rem;
    color: var(--text-body);
    line-height: 1.66;
    margin: 0;
}}

/* Timeline */
.timeline-row {{
    position: relative;
    padding-left: 26px;
    padding-bottom: 14px;
    border-left: 2px solid var(--border-bright);
    margin-left: 8px;
}}

.timeline-row:last-child {{
    border-left-color: transparent;
    padding-bottom: 0;
}}

.timeline-dot {{
    position: absolute;
    left: -8px;
    top: 24px;
    width: 14px;
    height: 14px;
    border-radius: 50%;
    border: 3px solid var(--bg);
}}

.td-emerald {{ background: var(--emerald); box-shadow: 0 0 10px rgba(52, 211, 153, 0.55); }}
.td-sky {{ background: var(--sky); box-shadow: 0 0 10px rgba(56, 189, 248, 0.45); }}
.td-indigo {{ background: var(--indigo); }}
.td-violet {{ background: var(--violet); }}

.card-top {{
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 12px;
    flex-wrap: wrap;
    margin-bottom: 8px;
}}

.card-role {{
    font-size: 1.18rem;
    font-weight: 800;
    color: var(--text);
    margin: 0;
    line-height: 1.3;
}}

.card-org {{
    font-size: 0.9rem;
    font-weight: 700;
    color: var(--sky);
    margin-top: 3px;
}}

.card-sub {{
    font-size: 0.82rem;
    color: var(--muted);
    margin-top: 2px;
}}

.pill {{
    display: inline-flex;
    align-items: center;
    gap: 5px;
    padding: 4px 11px;
    border-radius: 999px;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.73rem;
    font-weight: 600;
    white-space: nowrap;
}}

.pill.sky {{ background: var(--sky-soft); color: var(--sky); border: 1px solid rgba(56,189,248,0.35); }}
.pill.emerald {{ background: var(--emerald-soft); color: var(--emerald); border: 1px solid rgba(52,211,153,0.40); }}
.pill.violet {{ background: var(--violet-soft); color: var(--violet); border: 1px solid rgba(192,132,252,0.38); }}
.pill.amber {{ background: var(--amber-soft); color: var(--amber); border: 1px solid rgba(251,191,36,0.40); }}

.tech-wrap {{
    display: flex;
    flex-wrap: wrap;
    gap: 7px;
    margin: 12px 0;
}}

.tech-tag {{
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.76rem;
    font-weight: 600;
    padding: 4px 10px;
    border-radius: 8px;
    background: {T["pill_bg"]};
    border: 1px solid var(--border-bright);
    color: var(--text-body);
}}

.clean-ul {{
    margin: 8px 0 0 0;
    padding-left: 18px;
    color: var(--text-body);
    font-size: 0.91rem;
    line-height: 1.66;
}}

.clean-ul li {{
    margin-bottom: 5px;
}}

/* Hobbies Grid — 5 clean cards in 1 balanced row on desktop, graceful wrap on smaller viewports */
.hobby-grid {{
    display: grid;
    grid-template-columns: repeat(5, minmax(0, 1fr));
    gap: 10px;
    margin-top: 12px;
}}

@media (max-width: 960px) {{
    .hobby-grid {{
        grid-template-columns: repeat(auto-fit, minmax(165px, 1fr));
    }}
}}

.hobby-card {{
    background: var(--surface-2);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 13px 13px;
    transition: all 0.2s ease;
    min-width: 0;
}}

.hobby-card:hover {{
    border-color: var(--border-hover);
    transform: translateY(-2px);
}}

.hobby-name {{
    font-weight: 700;
    font-size: 0.9rem;
    color: var(--text);
    margin: 5px 0 3px 0;
}}

.hobby-note {{
    font-size: 0.8rem;
    color: var(--muted);
    line-height: 1.45;
}}

/* Resume Frame & Interactive Link Hotspots */
.resume-frame {{
    background: var(--surface);
    border: 1.5px solid var(--border);
    border-radius: 20px;
    padding: 18px;
    box-shadow: var(--shadow);
}}

.resume-stage {{
    position: relative;
    width: 100%;
    line-height: 0;
}}

.resume-img {{
    width: 100%;
    height: auto;
    border-radius: 10px;
    display: block;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.32);
}}

.resume-hotspot {{
    position: absolute;
    display: block;
    border-radius: 5px;
    cursor: pointer;
    background: transparent;
    border: 1.5px solid transparent;
    transition: background 0.16s ease, border-color 0.16s ease;
    z-index: 4;
}}

.resume-hotspot:hover {{
    background: rgba(56, 189, 248, 0.18);
    border-color: rgba(2, 132, 199, 0.72);
}}

/* ----------------------------------------------------------------
   STREAMLIT NATIVE BUTTONS & CHAT (MIDNIGHT BLUE HARMONY)
   ---------------------------------------------------------------- */
div.stButton > button {{
    background: {T["btn_bg"]} !important;
    color: var(--text) !important;
    border: 1.5px solid {T["btn_border"]} !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
    font-size: 0.84rem !important;
    min-height: 42px !important;
    padding: 0.45rem 0.75rem !important;
    line-height: 1.25 !important;
    transition: all 0.2s ease !important;
    box-shadow: none !important;
}}

div.stButton > button:hover {{
    background: {T["btn_hover"]} !important;
    border-color: var(--border-hover) !important;
    color: var(--text) !important;
    transform: translateY(-1px) !important;
}}

div.stButton > button[kind="primary"] {{
    background: linear-gradient(135deg, #0284c7 0%, #2563eb 55%, #4f46e5 100%) !important;
    border: 1.5px solid #38bdf8 !important;
    color: #ffffff !important;
    font-weight: 800 !important;
    box-shadow: 0 6px 20px rgba(56, 189, 248, 0.30) !important;
}}

div.stButton > button[kind="primary"] p {{
    color: #ffffff !important;
}}

div.stButton > button[kind="primary"]:hover {{
    background: linear-gradient(135deg, #0ea5e9 0%, #3b82f6 55%, #6366f1 100%) !important;
    border-color: #bae6fd !important;
    color: #ffffff !important;
}}

div[data-testid="stDownloadButton"] > button {{
    background: linear-gradient(135deg, #0284c7 0%, #2563eb 55%, #4f46e5 100%) !important;
    color: #ffffff !important;
    border: 1.5px solid #38bdf8 !important;
    border-radius: 14px !important;
    font-weight: 800 !important;
    font-size: 0.9rem !important;
    min-height: 48px !important;
    padding: 0.65rem 1rem !important;
    box-shadow: 0 6px 22px rgba(56, 189, 248, 0.34) !important;
    transition: all 0.2s ease !important;
}}

div[data-testid="stDownloadButton"] > button:hover {{
    background: linear-gradient(135deg, #0ea5e9 0%, #3b82f6 55%, #6366f1 100%) !important;
    border-color: #bae6fd !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 10px 28px rgba(56, 189, 248, 0.50) !important;
}}

div[data-testid="stDownloadButton"] > button p {{
    color: #ffffff !important;
    font-weight: 800 !important;
}}

/* Quick Inquiry Dropdown Card & Selectbox (Midnight Blue + Light Blue) */
div[data-testid="stVerticalBlockBorderWrapper"] {{
    background: var(--surface) !important;
    border: 1.5px solid var(--border-bright) !important;
    border-radius: 18px !important;
    padding: 14px 18px 16px 18px !important;
    margin-bottom: 14px !important;
    box-shadow: var(--shadow) !important;
}}

.dropdown-label {{
    display: flex;
    align-items: center;
    gap: 8px;
    color: var(--sky);
    font-size: 0.88rem;
    font-weight: 800;
    letter-spacing: 0.02em;
    margin-bottom: 8px;
}}

div[data-baseweb="select"] > div {{
    background-color: var(--surface-2) !important;
    border: 1.5px solid var(--border-bright) !important;
    border-radius: 12px !important;
    color: var(--text) !important;
    min-height: 46px !important;
    transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
}}

div[data-baseweb="select"] > div:hover,
div[data-baseweb="select"] > div:focus-within {{
    border-color: var(--sky) !important;
    box-shadow: 0 0 0 3px var(--sky-soft) !important;
}}

div[data-baseweb="select"] span,
div[data-baseweb="select"] input {{
    color: var(--text) !important;
    font-size: 0.93rem !important;
    font-weight: 600 !important;
}}

div[data-baseweb="select"] svg {{
    fill: var(--sky) !important;
    color: var(--sky) !important;
}}

ul[role="listbox"] {{
    background-color: var(--surface) !important;
    border: 1.5px solid var(--border-bright) !important;
    border-radius: 12px !important;
    padding: 4px !important;
}}

li[role="option"] {{
    color: var(--text) !important;
    font-size: 0.91rem !important;
    font-weight: 500 !important;
    padding: 10px 14px !important;
    border-radius: 8px !important;
}}

li[role="option"]:hover,
li[aria-selected="true"] {{
    background-color: var(--sky-soft) !important;
    color: var(--sky) !important;
    font-weight: 700 !important;
}}

/* Chat Messages */
[data-testid="stChatMessage"] {{
    background: {T["chat_bot_bg"]} !important;
    border: 1.5px solid var(--border) !important;
    border-radius: 16px !important;
    padding: 16px 20px !important;
    margin-bottom: 10px !important;
}}

[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li {{
    color: var(--text-body) !important;
    font-size: 0.94rem !important;
    line-height: 1.66 !important;
}}

[data-testid="stChatMessage"] h3 {{
    color: var(--text) !important;
    font-size: 1.12rem !important;
    font-weight: 800 !important;
    margin-top: 0 !important;
}}

[data-testid="stChatMessage"] strong {{
    color: var(--sky) !important;
}}

[data-testid="stChatMessage"] code {{
    background: var(--sky-soft) !important;
    color: var(--sky) !important;
    border-radius: 6px !important;
    padding: 1px 6px !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.82rem !important;
}}

[data-testid="stChatInput"] > div {{
    background: var(--surface-2) !important;
    border: 1.5px solid var(--border-bright) !important;
    border-radius: 18px !important;
}}

[data-testid="stChatInput"] > div:focus-within {{
    border-color: var(--sky) !important;
    box-shadow: 0 0 0 3px var(--sky-soft) !important;
}}

[data-testid="stChatInput"] textarea {{
    background: transparent !important;
    color: var(--text) !important;
    font-size: 0.94rem !important;
}}
</style>
""",
    unsafe_allow_html=True,
)

# ------------------------------------------------------------------
# MAIN TWO-COLUMN LAYOUT
# ------------------------------------------------------------------
left_col, right_col = st.columns([1, 2.65], gap="large")
p_info = PROFILE_DATA["personal"]

# ==================================================================
# LEFT COLUMN — SIGNATURE MIDNIGHT BLUE PROFILE PANEL WITH LOGOS
# ==================================================================
with left_col:
    neon_star_uri = _svg_data_uri(
        """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" fill="none">
            <defs>
                <linearGradient id="neonStarGrad" x1="0%" y1="0%" x2="100%" y2="100%">
                    <stop offset="0%" stop-color="#a855f7" />
                    <stop offset="50%" stop-color="#6366f1" />
                    <stop offset="100%" stop-color="#38bdf8" />
                </linearGradient>
            </defs>
            <path d="M50 0 C50 32 68 50 100 50 C68 50 50 68 50 100 C50 68 32 50 0 50 C32 50 50 32 50 0 Z" fill="url(#neonStarGrad)" />
        </svg>"""
    )
    neon_star_html = f'<img src="{neon_star_uri}" class="brand-star" alt="Brand Emblem" />'

    icon_color = "#38bdf8" if is_dark else "#0284c7"
    mail_uri = _svg_data_uri(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="{icon_color}"><path d="M20 4H4a2 2 0 00-2 2v12a2 2 0 002 2h16a2 2 0 002-2V6a2 2 0 00-2-2zm0 4l-8 5-8-5V6l8 5 8-5v2z"/></svg>'
    )
    phone_uri = _svg_data_uri(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="{icon_color}"><path d="M6.62 10.79a15.05 15.05 0 006.59 6.59l2.2-2.2a1 1 0 011.01-.24 11.36 11.36 0 003.56.57 1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1 11.36 11.36 0 00.57 3.56 1 1 0 01-.25 1.01l-2.2 2.22z"/></svg>'
    )
    pin_uri = _svg_data_uri(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="{icon_color}"><path d="M12 2C8.13 2 5 5.13 5 9c0 5.25 7 13 7 13s7-7.75 7-13c0-3.87-3.13-7-7-7zm0 9.5a2.5 2.5 0 110-5 2.5 2.5 0 010 5z"/></svg>'
    )

    avatar_html = (
        f'<img src="data:image/png;base64,{profile_b64}" class="avatar-halo" alt="Lohith Sankar S" />'
        if profile_b64
        else '<div class="avatar-halo" style="display:flex;align-items:center;justify-content:center;background:#0f172a;color:#fff;font-size:2rem;font-weight:800;">LS</div>'
    )

    linkedin_logo_html = (
        f'<img src="data:image/png;base64,{linkedin_b64}" class="connect-logo" alt="LinkedIn" />'
        if linkedin_b64
        else '<span style="font-size:1.1rem;">💼</span>'
    )

    gh_b64 = github_light_b64 if is_dark else github_dark_b64
    github_logo_html = (
        f'<img src="data:image/png;base64,{gh_b64}" class="connect-logo" alt="GitHub" />'
        if gh_b64
        else '<span style="font-size:1.1rem;">🐙</span>'
    )

    mail_img = (
        f'<img src="data:image/png;base64,{gmail_icon_b64}" class="contact-logo-img" alt="Gmail" />'
        if gmail_icon_b64
        else f'<img src="{mail_uri}" width="18" height="18" alt="Email" style="display:block;" />'
    )
    phone_img = (
        f'<img src="data:image/png;base64,{phone_icon_b64}" class="contact-logo-img" alt="Phone" />'
        if phone_icon_b64
        else f'<img src="{phone_uri}" width="18" height="18" alt="Phone" style="display:block;" />'
    )
    pin_img = (
        f'<img src="data:image/png;base64,{location_icon_b64}" class="contact-logo-img" alt="Location" />'
        if location_icon_b64
        else f'<img src="{pin_uri}" width="18" height="18" alt="Location" style="display:block;" />'
    )

    st.html(
        f"""
        <div class="sidebar-card fade-in">
            <div class="brand-row">
                {neon_star_html}
                <div>
                    <div class="brand-name">{p_info["name"]}</div>
                    <div class="brand-sub">B.Tech CSE (Artificial Intelligence)</div>
                </div>
            </div>

            <div class="avatar-wrap">{avatar_html}</div>

            <div class="status-pill">
                <span class="status-dot"></span>
                <span>KELTRON &middot; Software Group (AI)</span>
            </div>

            <div class="sidebar-label">CONNECT</div>
            <a class="connect-link" href="{p_info["linkedin"]}" target="_blank" rel="noopener noreferrer">
                {linkedin_logo_html}
                <span class="connect-text">Connect to LinkedIn</span>
                <span class="connect-arrow">&#10095;</span>
            </a>
            <a class="connect-link" href="{p_info["github"]}" target="_blank" rel="noopener noreferrer">
                {github_logo_html}
                <span class="connect-text">Connect to GitHub</span>
                <span class="connect-arrow">&#10095;</span>
            </a>

            <div class="sidebar-divider"></div>
            <div class="sidebar-label">CONTACT</div>

            <div class="contact-stack">
                <a class="contact-row" href="mailto:{p_info["email"]}">
                    <div class="contact-badge">{mail_img}</div>
                    <div class="contact-meta">
                        <span class="contact-k">Email</span>
                        <span class="contact-v accent">{p_info["email"]}</span>
                    </div>
                </a>
                <a class="contact-row" href="tel:+918547111656">
                    <div class="contact-badge">{phone_img}</div>
                    <div class="contact-meta">
                        <span class="contact-k">Phone</span>
                        <span class="contact-v">{p_info["phone"]}</span>
                    </div>
                </a>
                <div class="contact-row">
                    <div class="contact-badge">{pin_img}</div>
                    <div class="contact-meta">
                        <span class="contact-k">Location</span>
                        <span class="contact-v">{p_info["short_location"]}</span>
                    </div>
                </div>
            </div>

            <div class="script-footer">
                Build &bull; Learn &bull; Grow
                <div class="script-bar"></div>
            </div>
        </div>
        """
    )

    st.markdown("<div style='height:12px;'></div>", unsafe_allow_html=True)

    if resume_bytes:
        st.download_button(
            label="📄 Download Official Resume (PDF)",
            data=resume_bytes,
            file_name=resume_filename,
            mime="application/pdf",
            width="stretch",
            key="sidebar_resume_dl",
        )

    theme_btn_label = "☀️ Switch to Light Blue" if is_dark else "🌙 Switch to Midnight Blue"
    if st.button(theme_btn_label, width="stretch", key="theme_toggle_btn"):
        st.session_state.theme_mode = "light" if is_dark else "dark"
        st.rerun()

# ==================================================================
# RIGHT COLUMN — HERO, METRICS, NAVIGATION & INTERACTIVE VIEWS
# ==================================================================
with right_col:
    # 1. HERO BANNER (FLEX SPLIT — NO OVERLAP / CONVERGING)
    hero_dl_html = (
        f'<a class="hero-dl-pill" href="data:application/pdf;base64,{resume_b64}" download="{resume_filename}">'
        f'<span>📄</span><span>Download Official Resume (PDF)</span>'
        f'</a>'
        if resume_b64
        else ""
    )

    hero_loc_icon = (
        f'<img src="data:image/png;base64,{location_icon_b64}" width="16" height="16" alt="Location" style="vertical-align:-3px;margin-right:4px;" />'
        if location_icon_b64
        else "📍 "
    )

    st.html(
        f"""
        <div class="hero-banner fade-in">
            <div class="hero-left">
                <div class="hero-eyebrow">ARTIFICIAL INTELLIGENCE &bull; DATA SCIENCE &bull; EMBEDDED IOT &bull; SOFTWARE</div>
                <h1 class="hero-title">Lohith Sankar <span>S</span></h1>
                <div class="hero-sub">
                    B.Tech in <strong>Computer Science &amp; Engineering (AI)</strong><br>
                    Graduate Apprentice &middot; <strong>Software Group (AI) at KELTRON</strong>
                </div>
                <div class="hero-chips">
                    <span class="hero-chip emerald">🏛️ KELTRON SWG (AI) &middot; 18 Nov 2026 – 17 Nov 2027</span>
                    <span class="hero-chip">🏅 A+ Data Science &middot; ASAP Kerala &times; IISER TVM</span>
                    <span class="hero-chip violet">📄 Published &middot; ICSAIC-2026</span>
                </div>
                <div class="hero-actions">
                    {hero_dl_html}
                    <span class="hero-college">{hero_loc_icon}MBCET (Autonomous), Thiruvananthapuram</span>
                </div>
            </div>
            <div class="hero-right">
                <div class="hero-script">
                    Ideas<br><span style="font-size:1.35rem;font-weight:600;">into</span><br>Impact
                    <div class="hero-script-line"></div>
                </div>
            </div>
        </div>
        """
    )

    # 2. FOUR CLEAN METRIC CARDS
    st.html(
        """
        <div class="metric-grid fade-in">
            <div class="metric-card">
                <div class="metric-top">
                    <div class="metric-icon mi-emerald">🏛️</div>
                    <div class="metric-val mv-emerald">SWG (AI)</div>
                </div>
                <div class="metric-title">KELTRON Apprentice</div>
                <div class="metric-sub">ITBG &middot; Nov 2026 – Nov 2027</div>
            </div>
            <div class="metric-card">
                <div class="metric-top">
                    <div class="metric-icon mi-blue">🏅</div>
                    <div class="metric-val mv-blue">A+</div>
                </div>
                <div class="metric-title">Data Science (200h)</div>
                <div class="metric-sub">ASAP Kerala &times; IISER TVM</div>
            </div>
            <div class="metric-card">
                <div class="metric-top">
                    <div class="metric-icon mi-indigo">🚀</div>
                    <div class="metric-val mv-indigo">4+</div>
                </div>
                <div class="metric-title">AI, ML &amp; IoT Builds</div>
                <div class="metric-sub">Real-world end-to-end systems</div>
            </div>
            <div class="metric-card">
                <div class="metric-top">
                    <div class="metric-icon mi-violet">📄</div>
                    <div class="metric-val mv-violet">ICSAIC</div>
                </div>
                <div class="metric-title">Published Paper</div>
                <div class="metric-sub">2026 Research &amp; MBCET Expo</div>
            </div>
        </div>
        """
    )

    # 3. CLEAN 5-TAB NAVIGATION BAR (CONCISE LABELS, ZERO WRAPPING)
    nav_cols = st.columns(len(NAV_TABS), gap="small")
    for idx, (tab_id, tab_label) in enumerate(NAV_TABS):
        with nav_cols[idx]:
            btype = "primary" if st.session_state.active_tab == tab_id else "secondary"
            if st.button(tab_label, key=f"nav_{tab_id}", type=btype, width="stretch"):
                st.session_state.active_tab = tab_id
                st.rerun()

    st.markdown("<div style='height:12px;'></div>", unsafe_allow_html=True)

    # ==============================================================
    # TAB 1: INTERACTIVE DIGITAL TWIN CHAT
    # ==============================================================
    if st.session_state.active_tab == "twin":
        head_c1, head_c2 = st.columns([4.2, 1.2], vertical_alignment="center")
        with head_c1:
            st.html(
                """
                <div class="section-head">
                    <div class="section-kicker">INTERACTIVE PORTFOLIO CONVERSATION</div>
                    <h2 class="section-title">Chat with Lohith's Digital Twin</h2>
                    <p class="section-desc">Warm, resume-grounded first-person answers — pick an inquiry from the dropdown or ask in your own words.</p>
                </div>
                """
            )
        with head_c2:
            if st.session_state.chat_history:
                if st.button("✨ Clear Chat", key="clear_chat_btn", width="stretch"):
                    st.session_state.chat_history = []
                    st.rerun()

        # Sleek Quick Inquiry Dropdown Card (user-preferred UX)
        faq_options = [
            "--- Choose a question to ask immediately, or type below ---",
            "👋 Who is Lohith? (Story & Engineering Philosophy)",
            "🏛️ What do you do at KELTRON SWG (AI)?",
            "🏅 Tell me about your ASAP Kerala × IISER TVM Data Science (A+)",
            "🛡️ Walk me through ZenGuard & Zenbot (ICSAIC-2026 Publication)",
            "⚡ How does Genei AI Voice Assistant work?",
            "⚽ Tell me about FootLink (24,000+ Players · R² = 0.8947)",
            "🚙 Tell me about the Autonomous Wildlife Tour Guide Vehicle",
            "💻 What is your complete technical skill set?",
            "🎓 Education, Credentials & Research Recognition",
            "🎨 Beyond Coding — Hobbies, Languages & Contact",
            "📄 How can I view or download your official resume?",
        ]

        faq_query_map = {
            "👋 Who is Lohith? (Story & Engineering Philosophy)": "Who is Lohith?",
            "🏛️ What do you do at KELTRON SWG (AI)?": "What do you do at KELTRON?",
            "🏅 Tell me about your ASAP Kerala × IISER TVM Data Science (A+)": "Tell me about your IISER Data Science A+ certificate",
            "🛡️ Walk me through ZenGuard & Zenbot (ICSAIC-2026 Publication)": "Walk me through ZenGuard & Zenbot",
            "⚡ How does Genei AI Voice Assistant work?": "How does Genei AI work?",
            "⚽ Tell me about FootLink (24,000+ Players · R² = 0.8947)": "Tell me about FootLink",
            "🚙 Tell me about the Autonomous Wildlife Tour Guide Vehicle": "Tell me about the Wildlife Tour Guide Vehicle",
            "💻 What is your complete technical skill set?": "What is your complete technical skill set?",
            "🎓 Education, Credentials & Research Recognition": "Tell me about your education and credentials",
            "🎨 Beyond Coding — Hobbies, Languages & Contact": "What are your hobbies and how can I contact you?",
            "📄 How can I view or download your official resume?": "How can I download your official resume?",
        }

        def _on_faq_change() -> None:
            sel = st.session_state.get("quick_inquiry_select")
            if sel and not sel.startswith("---"):
                mapped_q = faq_query_map.get(sel, sel)
                if not st.session_state.chat_history or st.session_state.chat_history[-1].get("content") != mapped_q:
                    _ask_twin(mapped_q)
                st.session_state.quick_inquiry_select = faq_options[0]

        with st.container(border=True):
            st.html('<div class="dropdown-label">⚡ Inquire via Quick Dropdown</div>')
            st.selectbox(
                "Inquire via Quick Dropdown",
                faq_options,
                key="quick_inquiry_select",
                on_change=_on_faq_change,
                label_visibility="collapsed",
            )

        twin_av = (
            f'<img src="data:image/png;base64,{profile_b64}" class="twin-av" alt="Lohith" />'
            if profile_b64
            else '<span style="font-size:1.7rem;">👨‍💻</span>'
        )
        st.html(
            f"""
            <div class="twin-card fade-in">
                <div class="twin-head">
                    {twin_av}
                    <div>
                        <div class="twin-title">Hello! 👋 <span>I'm Lohith's AI Portfolio Digital Twin.</span></div>
                        <div class="twin-sub">Grounded in Lohith_Sankar_S_Resume.pdf &middot; Instant &amp; accurate</div>
                    </div>
                </div>
                <p class="twin-body">
                    I'm someone who likes figuring out how things work — and then building something useful with that understanding.
                    Currently serving as a <strong>Graduate Apprentice in KELTRON's Software Group (AI)</strong> with an
                    <strong>A+ Data Science certification from ASAP Kerala &amp; IISER Thiruvananthapuram</strong>,
                    I love turning AI into systems people can actually wear, drive, or rely on.<br><br>
                    Pick a question from the <strong>Quick Dropdown</strong> above or type your own question below!
                </p>
            </div>
            """
        )

        if st.session_state.chat_history:
            st.markdown("<div style='height:8px;'></div>", unsafe_allow_html=True)
            for msg in st.session_state.chat_history:
                av = profile_path if (msg["role"] == "assistant" and profile_path) else ("🤖" if msg["role"] == "assistant" else "👤")
                with st.chat_message(msg["role"], avatar=av):
                    st.markdown(msg["content"])

            last_user_q = next(
                (m["content"] for m in reversed(st.session_state.chat_history) if m["role"] == "user"),
                "",
            )
            followups = get_followup_suggestions(last_user_q)
            st.markdown(
                "<div style='font-size:0.78rem;font-weight:700;color:var(--muted);margin:10px 0 6px 2px;'>Continue exploring:</div>",
                unsafe_allow_html=True,
            )
            f_cols = st.columns(len(followups), gap="small")
            for f_idx, f_q in enumerate(followups):
                with f_cols[f_idx]:
                    if st.button(f"↳ {f_q}", key=f"followup_{len(st.session_state.chat_history)}_{f_idx}", width="stretch"):
                        _ask_twin(f_q)
                        st.rerun()

        typed = st.chat_input("Ask a question about Lohith's KELTRON role, IISER certification, projects, or skills...")
        if typed and typed.strip():
            _ask_twin(typed)
            st.rerun()

    # ==============================================================
    # TAB 2: JOURNEY & CREDENTIALS (CHRONOLOGICAL TIMELINE)
    # ==============================================================
    elif st.session_state.active_tab == "journey":
        st.html(
            """
            <div class="section-head fade-in">
                <div class="section-kicker">EXPERIENCE, CERTIFICATIONS &amp; ACADEMICS</div>
                <h2 class="section-title">Journey &amp; Credentials</h2>
                <p class="section-desc">Apprenticeship in KELTRON SWG (AI), ASAP Kerala &times; IISER TVM A+ certification, prior analytics work, research, and academics.</p>
            </div>
            """
        )

        for exp in PROFILE_DATA["experience"]:
            is_curr = exp["id"] == "keltron"
            dot_cls = "td-emerald" if is_curr else "td-sky"
            pill_cls = "emerald" if is_curr else "sky"
            tags_html = "".join(f'<span class="tech-tag">{t}</span>' for t in exp["tech_stack"])
            bullets_html = "".join(f"<li>{c}</li>" for c in exp["contributions"])

            st.html(
                f"""
                <div class="timeline-row fade-in">
                    <span class="timeline-dot {dot_cls}"></span>
                    <div class="panel-card">
                        <div class="card-top">
                            <div>
                                <div style="margin-bottom:6px;"><span class="pill {pill_cls}">{exp["badge"]}</span></div>
                                <h3 class="card-role">{exp["role"]}</h3>
                                <div class="card-org">{exp["company"]}</div>
                                <div class="card-sub">{exp["division"]} &middot; 📍 {exp["location"]}</div>
                            </div>
                            <span class="pill {pill_cls}">🗓️ {exp["period"]}</span>
                        </div>
                        <p style="color:var(--text-body);font-size:0.92rem;line-height:1.65;margin:8px 0 4px 0;">{exp["overview"]}</p>
                        <div class="tech-wrap">{tags_html}</div>
                        <ul class="clean-ul">{bullets_html}</ul>
                    </div>
                </div>
                """
            )

        for cert in PROFILE_DATA["certifications"]:
            cert_metrics = "".join(
                f'<span class="tech-tag">{m}</span>' for m in cert.get("metrics", [])
            )
            st.html(
                f"""
                <div class="timeline-row fade-in">
                    <span class="timeline-dot td-sky"></span>
                    <div class="panel-card">
                        <div class="card-top">
                            <div>
                                <div style="margin-bottom:6px;"><span class="pill sky">🏅 CERTIFICATION &middot; {cert["grade"]}</span></div>
                                <h3 class="card-role">{cert["title"]} ({cert["duration_hours"]})</h3>
                                <div class="card-org">{cert["issuer"]}</div>
                                <div class="card-sub">Cert No: {cert["cert_no"]} &middot; Issued {cert["issued_date"]}</div>
                            </div>
                            <span class="pill sky">🗓️ {cert["exact_dates"]}</span>
                        </div>
                        <div class="tech-wrap">{cert_metrics}</div>
                        <p style="color:var(--text-body);font-size:0.92rem;line-height:1.65;margin:6px 0 0 0;">{cert["highlights"]}</p>
                    </div>
                </div>
                """
            )

        st.html(
            """
            <div class="timeline-row fade-in">
                <span class="timeline-dot td-violet"></span>
                <div class="panel-card">
                    <div class="card-top">
                        <div>
                            <div style="margin-bottom:6px;"><span class="pill violet">📄 PEER-REVIEWED PUBLICATION</span></div>
                            <h3 class="card-role">ICSAIC-2026 (NICHE) &middot; MBCET 2026 Tech Exhibition</h3>
                            <div class="card-org">ZenGuard — Real-time AI Stress Detection &amp; Management System</div>
                        </div>
                        <span class="pill violet">2026</span>
                    </div>
                    <p style="color:var(--text-body);font-size:0.92rem;line-height:1.65;margin:6px 0 0 0;">
                        Published research on real-time wearable stress prediction using multi-sensor physiological data and Random Forest classification, selected for showcase at the MBCET 2026 Tech Exhibition.
                    </p>
                </div>
            </div>
            """
        )

        for edu in PROFILE_DATA["education"]:
            st.html(
                f"""
                <div class="timeline-row fade-in">
                    <span class="timeline-dot td-indigo"></span>
                    <div class="panel-card">
                        <div class="card-top">
                            <div>
                                <h3 class="card-role">{edu["degree"]}</h3>
                                <div class="card-org">{edu["institution"]}</div>
                            </div>
                            <div style="display:flex;gap:8px;flex-wrap:wrap;">
                                <span class="pill sky">{edu["score"]}</span>
                                <span class="pill sky">🗓️ {edu["period"]}</span>
                            </div>
                        </div>
                        <p style="color:var(--text-body);font-size:0.9rem;line-height:1.6;margin:6px 0 0 0;">{edu["highlights"]}</p>
                    </div>
                </div>
                """
            )

    # ==============================================================
    # TAB 3: PROJECTS GALLERY (FILTERABLE + ASK TWIN BUTTON)
    # ==============================================================
    elif st.session_state.active_tab == "projects":
        st.html(
            """
            <div class="section-head fade-in">
                <div class="section-kicker">FLAGSHIP ENGINEERING BUILDS</div>
                <h2 class="section-title">Featured Projects</h2>
                <p class="section-desc">End-to-end systems spanning Machine Learning, Generative AI, full-stack web apps, and embedded IoT.</p>
            </div>
            """
        )

        categories = ["All", "AI & IoT", "Generative AI", "Machine Learning", "Robotics & CV"]
        f_cols = st.columns(len(categories), gap="small")
        for idx, cat in enumerate(categories):
            with f_cols[idx]:
                btype = "primary" if st.session_state.project_filter == cat else "secondary"
                if st.button(cat, key=f"pfilter_{cat}", type=btype, width="stretch"):
                    st.session_state.project_filter = cat
                    st.rerun()

        st.markdown("<div style='height:10px;'></div>", unsafe_allow_html=True)

        visible_projects = [
            p
            for p in PROFILE_DATA["projects"]
            if st.session_state.project_filter == "All" or p["category"] == st.session_state.project_filter
        ]

        for proj in visible_projects:
            tags_html = "".join(f'<span class="tech-tag">{s}</span>' for s in proj["stack"])
            metrics_html = "".join(
                f'<span class="pill emerald">{m}</span>' for m in proj.get("metrics", [])
            )
            feats_html = "".join(f"<li>{f}</li>" for f in proj["key_features"])
            pub_badge = (
                '<span class="pill violet">🏆 Published &middot; ICSAIC-2026</span>'
                if proj.get("publication")
                else ""
            )

            st.html(
                f"""
                <div class="panel-card fade-in">
                    <div style="margin-bottom:8px;display:flex;flex-wrap:wrap;align-items:center;gap:8px;">
                        <span class="pill sky">{proj["category_label"]}</span>
                        {pub_badge}
                        {metrics_html}
                    </div>
                    <h3 class="card-role" style="font-size:1.28rem;">{proj["name"]}</h3>
                    <div class="card-org" style="margin-bottom:10px;">{proj["tagline"]}</div>
                    <p style="color:var(--text-body);font-size:0.93rem;line-height:1.66;margin:0 0 10px 0;">{proj["description"]}</p>
                    <div class="tech-wrap">{tags_html}</div>
                    <ul class="clean-ul">{feats_html}</ul>
                </div>
                """
            )
            b_col, _ = st.columns([1.4, 2.6])
            with b_col:
                if st.button(f"💬 Ask Twin about {proj['short_name']} →", key=f"ask_{proj['id']}", width="stretch"):
                    _ask_twin(proj["ask_prompt"], switch_to_twin=True)
                    st.rerun()
            st.markdown("<div style='height:8px;'></div>", unsafe_allow_html=True)

    # ==============================================================
    # TAB 4: SKILLS & BEYOND CODING
    # ==============================================================
    elif st.session_state.active_tab == "skills":
        st.html(
            """
            <div class="section-head fade-in">
                <div class="section-kicker">CAPABILITIES &amp; PERSONALITY</div>
                <h2 class="section-title">Skills &amp; Beyond the Code</h2>
                <p class="section-desc">Core engineering toolbelt paired with the creative hobbies that keep ideas fresh.</p>
            </div>
            """
        )

        sk = PROFILE_DATA["skills"]
        skill_groups = [
            ("🧠 AI, Data Science & Core Fundamentals", sk["fundamentals"]),
            ("⚡ Programming Languages", sk["languages"]),
            ("🌐 Web & Mobile Frameworks", sk["web_and_apps"]),
            ("🗄️ Databases", sk["databases"]),
            ("🔌 IoT, GUI & Creative Tech", sk["other_technical"]),
            ("🤝 Human & Soft Skills", sk["soft_skills"]),
        ]

        c1, c2 = st.columns(2, gap="medium")
        for idx, (title, items) in enumerate(skill_groups):
            target = c1 if idx % 2 == 0 else c2
            pills = "".join(f'<span class="tech-tag">{item}</span>' for item in items)
            with target:
                st.html(
                    f"""
                    <div class="panel-card fade-in" style="padding:18px 20px;">
                        <div style="font-weight:800;font-size:0.95rem;color:var(--text);margin-bottom:10px;">{title}</div>
                        <div class="tech-wrap" style="margin:0;">{pills}</div>
                    </div>
                    """
                )

        langs_html = "".join(
            f'<span class="pill sky">{lang}</span>'
            for lang in PROFILE_DATA["additional"]["languages_spoken"]
        )
        hobbies_html = "".join(
            f"""
            <div class="hobby-card">
                <div style="font-size:1.3rem;">{h["icon"]}</div>
                <div class="hobby-name">{h["name"]}</div>
                <div class="hobby-note">{h["note"]}</div>
            </div>
            """
            for h in PROFILE_DATA["additional"]["interests_and_hobbies"]
        )

        st.html(
            f"""
            <div class="panel-card fade-in" style="margin-top:6px;">
                <div class="section-kicker">THE HUMAN BEHIND THE CODE</div>
                <h3 class="card-role" style="margin-bottom:10px;">Languages &amp; Personal Interests</h3>
                <div style="display:flex;flex-wrap:wrap;gap:8px;margin-bottom:12px;">
                    {langs_html}
                </div>
                <div class="hobby-grid">
                    {hobbies_html}
                </div>
            </div>
            """
        )

    # ==============================================================
    # TAB 5: OFFICIAL RESUME PREVIEW & DOWNLOAD
    # ==============================================================
    elif st.session_state.active_tab == "resume":
        r_c1, r_c2 = st.columns([3.2, 1.4], vertical_alignment="center")
        with r_c1:
            st.html(
                """
                <div class="section-head fade-in">
                    <div class="section-kicker">OFFICIAL DOCUMENT &middot; DECEMBER 2026</div>
                    <h2 class="section-title">Official Resume</h2>
                    <p class="section-desc">Latest 1-page A4 resume featuring KELTRON SWG (AI) apprenticeship and ASAP Kerala &times; IISER TVM A+ certification — click any link directly on the page or download the interactive PDF.</p>
                </div>
                """
            )
        with r_c2:
            if resume_bytes:
                st.download_button(
                    label="📄 Download PDF",
                    data=resume_bytes,
                    file_name=resume_filename,
                    mime="application/pdf",
                    width="stretch",
                    key="resume_tab_dl",
                )

        if resume_preview_b64:
            hotspots_html = "".join(
                f'<a class="resume-hotspot" href="{hs["uri"]}" '
                f'{"target=\"_blank\" rel=\"noopener noreferrer\" " if hs["external"] else ""}'
                f'title="{hs["title"]}" aria-label="{hs["title"]}" '
                f'style="left:{hs["left"]:.3f}%;top:{hs["top"]:.3f}%;width:{hs["width"]:.3f}%;height:{hs["height"]:.3f}%;"></a>'
                for hs in resume_hotspots
            )
            st.html(
                f"""
                <div class="resume-frame fade-in">
                    <div class="resume-stage">
                        <img src="data:image/png;base64,{resume_preview_b64}" class="resume-img" alt="Lohith Sankar S Official Resume" />
                        {hotspots_html}
                    </div>
                </div>
                """
            )
        elif resume_b64:
            st.html(
                f'<iframe src="data:application/pdf;base64,{resume_b64}" width="100%" height="920" style="border:1.5px solid var(--border);border-radius:18px;"></iframe>'
            )
        else:
            st.info("Place `Lohith_Sankar_S_Resume.pdf` in the project directory to preview and download.")
