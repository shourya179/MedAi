import streamlit as st

# ── Switch the whole look here: "light" or "dark" ─────────────────────────
# (also copy the matching config file into .streamlit/config.toml)
ACTIVE = "light"

PALETTES = {
    "light": dict(
        bg="#F4F7FB", surface="#FFFFFF", surface2="#EEF3FA", border="#DCE4F0",
        text="#1E293B", title="#0F172A", muted="#64748B",
        primary="#2563EB", primary2="#1D4ED8",
        danger="#DC2626", warn="#D97706", ok="#059669", track="#E2E8F0",
        hero="linear-gradient(135deg,#1E3A8A,#2563EB 60%,#0EA5E9)",
        shadow="0 1px 2px rgba(15,23,42,.05),0 8px 24px rgba(15,23,42,.06)",
        sidebar="#FFFFFF",
        warn_bg="#FFFBEB", warn_border="#FDE68A", warn_text="#92400E",
        nav_bg="#EAF1FF", nav_border="#BFD4FF", nav_text="#1D4ED8",
    ),
    "dark": dict(
        bg="#0A1020", surface="#0F1830", surface2="#16223D", border="#23314F",
        text="#E6EDF7", title="#FFFFFF", muted="#94A3B8",
        primary="#3B82F6", primary2="#1D4ED8",
        danger="#F87171", warn="#FBBF24", ok="#34D399", track="#23314F",
        hero="linear-gradient(135deg,#0B2A6F,#1D4ED8 60%,#2563EB)",
        shadow="none",
        sidebar="#0F1830",
        warn_bg="rgba(251,191,36,.08)", warn_border="rgba(251,191,36,.25)", warn_text="#FCD34D",
        nav_bg="rgba(59,130,246,.18)", nav_border="rgba(59,130,246,.5)", nav_text="#FFFFFF",
    ),
}
P = PALETTES[ACTIVE]

NAV = [
    ("app.py", "Home", "🏠"),
    ("pages/1_predict.py", "Diabetes", "🔬"),
    ("pages/2_heart.py", "Heart", "❤️"),
    ("pages/3_chat.py", "Chat", "💬"),
    ("pages/4_imaging.py", "X-Ray", "🩺"),
]

STATIC_CSS = """
html,body,.stApp,.stMarkdown,.stButton button,input,textarea{font-family:'Inter',sans-serif}
.stApp{background:var(--bg);color:var(--text)}
.stApp,.stApp p,.stApp li,.stApp label,.stApp span,.stApp h1,.stApp h2,.stApp h3,.stApp h4,[data-testid="stWidgetLabel"] p,[data-testid="stMarkdownContainer"] p{color:var(--text)}
[data-testid="stCaptionContainer"],[data-testid="stCaptionContainer"] p{color:var(--muted)}
[data-testid="stSidebarNav"],footer{display:none !important}
header[data-testid="stHeader"]{background:transparent}
.block-container{max-width:1180px;padding:1.4rem 1.6rem 3rem}

input,textarea{color:var(--text) !important;-webkit-text-fill-color:var(--text) !important}
[data-baseweb="input"],[data-baseweb="base-input"],[data-baseweb="select"]>div,[data-testid="stChatInput"]>div{background:var(--surface2) !important;border-color:var(--border) !important;border-radius:10px}
[data-testid="stFileUploaderDropzone"]{background:var(--surface2);border:1.5px dashed var(--border);border-radius:14px}
[data-testid="stFileUploaderDropzoneInstructions"] *{color:var(--muted)}
[data-testid="stChatMessage"]{background:var(--surface);border:1px solid var(--border);border-radius:14px}
[data-testid="stImage"] img{border-radius:12px;width:100%}
[data-testid="stNumberInput"] label p,[data-testid="stSelectbox"] label p{font-size:13px;font-weight:600}

.stButton>button{width:100%;border-radius:10px;font-weight:600;border:1px solid var(--border);background:var(--surface);color:var(--text);transition:all .15s}
.stButton>button:hover{border-color:var(--primary);color:var(--primary)}
.stButton>button[kind="primary"],.stButton>button[data-testid="stBaseButton-primary"]{background:linear-gradient(135deg,var(--primary2),var(--primary));border:none;color:#fff;padding:.65rem}
.stButton>button[kind="primary"]:hover,.stButton>button[data-testid="stBaseButton-primary"]:hover{color:#fff;filter:brightness(1.08)}
a[data-testid="stPageLink-NavLink"]{border-radius:10px;border:1px solid var(--border);justify-content:center;background:var(--surface2);padding:.5rem;text-decoration:none}

[data-testid="stSidebar"]{background:var(--sidebar);border-right:1px solid var(--border)}
[data-testid="stSidebar"]>div:first-child{background:var(--sidebar)}
.brand{display:flex;align-items:center;gap:12px;padding:6px 4px 18px;border-bottom:1px solid var(--border);margin-bottom:6px}
.brand-ico{width:42px;height:42px;border-radius:12px;background:linear-gradient(135deg,#1D4ED8,#38BDF8);display:flex;align-items:center;justify-content:center;font-size:22px}
.brand-name{font-size:20px;font-weight:800;color:var(--title);line-height:1.1}
.brand-sub{font-size:12px;color:var(--muted)}
.side-label{font-size:11px;font-weight:700;color:var(--muted);text-transform:uppercase;letter-spacing:.9px;margin:16px 4px 6px}
[data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"]{justify-content:flex-start;background:transparent;border:1px solid transparent;color:var(--muted);padding:.6rem .8rem;margin-bottom:2px}
[data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"]:hover{background:var(--surface2);color:var(--text)}
[data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"] p{margin:0;font-weight:600;font-size:14.5px;color:inherit}
[data-testid="stSidebar"] a[aria-current="page"]{background:var(--nav_bg);border-color:var(--nav_border);color:var(--nav_text)}
.side-note{margin-top:22px;padding:12px 14px;border-radius:12px;background:var(--warn_bg);border:1px solid var(--warn_border);color:var(--warn_text);font-size:12px;line-height:1.5}

.st-key-chips [data-testid="stHorizontalBlock"]{flex-wrap:nowrap;overflow-x:auto;gap:.5rem;scrollbar-width:thin;padding-bottom:6px}
.st-key-chips [data-testid="stColumn"],.st-key-chips [data-testid="column"]{min-width:max-content !important;flex:0 0 auto !important;width:auto !important}
.st-key-chips button{border-radius:99px;white-space:nowrap;width:auto;font-size:13px}

[class*="st-key-panel"]{background:var(--surface);border:1px solid var(--border);border-radius:16px;padding:22px;box-shadow:var(--shadow)}
[class*="st-key-card_"]{background:var(--surface);border:1px solid var(--border);border-radius:16px;padding:20px 20px 14px;box-shadow:var(--shadow);transition:transform .15s,border-color .15s}
[class*="st-key-card_"]:hover{border-color:var(--primary);transform:translateY(-2px)}

.hero{background:radial-gradient(900px 300px at 85% -20%,rgba(255,255,255,.22),transparent),var(--hero);border-radius:22px;padding:52px 40px;text-align:center;margin:6px 0 22px}
.hero-ico{font-size:30px;margin-bottom:6px}
.hero-title{font-size:50px;font-weight:800;letter-spacing:-1.5px;color:#fff;line-height:1.1}
.hero p{font-size:17px;color:rgba(255,255,255,.88);margin:14px auto 0;max-width:640px;line-height:1.6}
.hero-tags span{display:inline-block;margin:16px 5px 0;padding:5px 13px;border-radius:99px;background:rgba(255,255,255,.18);font-size:12.5px;font-weight:600;color:#fff}
.stat{background:var(--surface);border:1px solid var(--border);border-radius:14px;padding:18px;text-align:center;box-shadow:var(--shadow)}
.stat-num{font-size:28px;font-weight:800;color:var(--title)}
.stat-lab{font-size:12px;color:var(--muted);margin-top:2px;text-transform:uppercase;letter-spacing:.5px}
.section{font-size:12px;font-weight:700;color:var(--muted);text-transform:uppercase;letter-spacing:.8px;margin:22px 0 10px}
.feat-tile{width:46px;height:46px;border-radius:13px;display:flex;align-items:center;justify-content:center;font-size:24px;margin-bottom:6px}
.feat-title{font-size:16px;font-weight:700;margin:8px 0 4px;color:var(--title)}
.feat-desc{font-size:13px;color:var(--muted);line-height:1.55;min-height:62px}
.feat-meta{font-size:12px;color:var(--primary);font-weight:600;margin:8px 0 12px}
.chip{display:inline-block;margin:6px 6px 0 0;padding:5px 12px;border-radius:99px;background:var(--surface2);border:1px solid var(--border);font-size:12.5px;color:var(--text)}
.kv{display:flex;justify-content:space-between;padding:8px 0;border-bottom:1px solid var(--border);font-size:13.5px}
.kv span:last-child{color:var(--muted)}
.how{background:var(--surface);border:1px solid var(--border);border-radius:14px;padding:18px;height:100%;box-shadow:var(--shadow)}
.how-num{width:28px;height:28px;border-radius:50%;background:var(--primary);color:#fff;font-weight:700;font-size:13px;display:flex;align-items:center;justify-content:center;margin-bottom:10px}
.how-title{font-weight:700;color:var(--title);margin-bottom:4px}
.how-desc{font-size:13px;color:var(--muted);line-height:1.55}

.page-head{display:flex;gap:14px;align-items:center;margin:4px 0 12px}
.page-ico{font-size:28px;width:54px;height:54px;display:flex;align-items:center;justify-content:center;background:var(--surface);border:1px solid var(--border);border-radius:14px;box-shadow:var(--shadow)}
.page-title{font-size:26px;font-weight:800;color:var(--title);line-height:1.2}
.page-sub{font-size:14px;color:var(--muted);margin-top:3px}
.meta{margin:0 0 14px}

.result{text-align:center}
.ring{width:176px;height:176px;border-radius:50%;display:flex;align-items:center;justify-content:center;margin:6px auto 14px}
.ring-inner{width:140px;height:140px;border-radius:50%;background:var(--surface);display:flex;flex-direction:column;align-items:center;justify-content:center}
.ring-val{font-size:32px;font-weight:800;line-height:1}
.ring-lab{font-size:11px;color:var(--muted);margin-top:6px;text-transform:uppercase;letter-spacing:.6px}
.pill{display:inline-block;padding:5px 14px;border-radius:99px;font-size:12px;font-weight:700;letter-spacing:.3px}
.result-msg{font-size:14px;color:var(--muted);line-height:1.6;margin:12px 0 4px}
.steps-title{font-size:12px;font-weight:700;color:var(--muted);text-transform:uppercase;letter-spacing:.8px;text-align:left;margin-top:16px}
.steps{text-align:left;font-size:13.5px;line-height:1.9;padding-left:18px;margin:6px 0 0}
.bars{text-align:left;margin-top:14px}
.bar-top{display:flex;justify-content:space-between;font-size:13px;color:var(--muted);margin-bottom:5px}
.bar{height:9px;border-radius:99px;background:var(--track);overflow:hidden;margin-bottom:12px}
.bar span{display:block;height:100%;border-radius:99px}
.empty{text-align:center;padding:46px 16px;color:var(--muted);font-size:14px;line-height:1.6}
.empty-ico{font-size:40px;margin-bottom:10px}
.footnote{margin-top:26px;padding:12px 16px;border-radius:12px;background:var(--warn_bg);border:1px solid var(--warn_border);color:var(--warn_text);font-size:12.5px;text-align:center}

@media (max-width:640px){
.block-container{padding:.8rem .8rem 3rem}
.hero{padding:30px 18px}
.hero-title{font-size:34px}
.page-title{font-size:21px}
.ring{width:150px;height:150px}
.ring-inner{width:118px;height:118px}
.ring-val{font-size:26px}
[class*="st-key-panel"]{padding:16px}
.feat-desc{min-height:0}
.st-key-stats [data-testid="stHorizontalBlock"]{flex-wrap:wrap}
.st-key-stats [data-testid="stColumn"],.st-key-stats [data-testid="column"]{min-width:calc(50% - .5rem) !important;flex:1 1 calc(50% - .5rem) !important}
}
"""


def _root_vars() -> str:
    return ":root{" + ";".join(f"--{k}:{v}" for k, v in P.items()) + "}"


def html(s: str):
    """Render HTML safely: strip indentation/newlines so markdown never treats it as code."""
    st.markdown(" ".join(line.strip() for line in s.strip().splitlines()), unsafe_allow_html=True)


def setup_page(title: str, icon: str):
    st.set_page_config(page_title=title, page_icon=icon, layout="wide", initial_sidebar_state="expanded")
    html("<style>@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');"
         + _root_vars() + STATIC_CSS + "</style>")


def render_nav():
    """Left sidebar: brand, tool menu and a short disclaimer."""
    with st.sidebar:
        html('<div class="brand"><div class="brand-ico">🏥</div><div><div class="brand-name">MediAI</div><div class="brand-sub">AI health tools</div></div></div>')
        html('<div class="side-label">Tools</div>')
        for path, label, icon in NAV:
            st.page_link(path, label=label, icon=icon)
        html('<div class="side-note">⚠️ Educational project. Not a substitute for professional medical advice.</div>')


def page_header(icon: str, title: str, sub: str):
    html(f'<div class="page-head"><div class="page-ico">{icon}</div><div><div class="page-title">{title}</div><div class="page-sub">{sub}</div></div></div>')


def meta_strip(items: list):
    html('<div class="meta">' + "".join(f'<span class="chip">{i}</span>' for i in items) + "</div>")


def section(label: str):
    html(f'<div class="section">{label}</div>')


def empty_state(icon: str, text: str):
    html(f'<div class="empty"><div class="empty-ico">{icon}</div>{text}</div>')


def footer():
    html('<div class="footnote">⚠️ MediAI is an educational project, not a medical device. Always consult a qualified doctor.</div>')


def risk_level(p: float):
    if p >= 0.5:
        return "High risk", P["danger"], "high"
    if p >= 0.3:
        return "Moderate", P["warn"], "mid"
    return "Low risk", P["ok"], "low"


def risk_card(prob: float, subject: str, steps_high: list, steps_ok: list):
    label, color, level = risk_level(prob)
    msgs = {
        "high": f"The model flagged an elevated {subject} risk. This is not a diagnosis, so please speak with a doctor.",
        "mid": "Below the model's alert threshold, but a few of your values may be worth keeping an eye on.",
        "low": "The model did not flag an elevated risk based on these values.",
    }
    steps = "".join(f"<li>{s}</li>" for s in (steps_high if level == "high" else steps_ok))
    html(f'''<div class="result">
      <div class="ring" style="background:conic-gradient({color} {prob*100:.1f}%, var(--track) 0)">
        <div class="ring-inner"><div class="ring-val" style="color:{color}">{prob*100:.1f}%</div><div class="ring-lab">{subject} risk</div></div>
      </div>
      <span class="pill" style="background:{color}1F;color:{color};border:1px solid {color}55">{label}</span>
      <div class="result-msg">{msgs[level]}</div>
      <div class="steps-title">Suggested next steps</div>
      <ul class="steps">{steps}</ul>
    </div>''')


def xray_card(pred: int, normal_p: float, pneu_p: float):
    if pred == 1:
        color, label, conf = P["danger"], "Pneumonia indicators", pneu_p
        msg = "The model found patterns consistent with pneumonia. Only a radiologist or doctor can confirm this."
        steps = ["See a doctor or pulmonologist soon", "A radiologist should review the original scan", "Mention any cough, fever or breathing difficulty"]
    else:
        color, label, conf = P["ok"], "Looks normal", normal_p
        msg = "The model did not find patterns associated with pneumonia in this image."
        steps = ["Keep up regular health check-ups", "See a doctor if symptoms persist", "A normal result here does not rule out other conditions"]
    items = "".join(f"<li>{s}</li>" for s in steps)
    html(f'''<div class="result">
      <div class="ring" style="background:conic-gradient({color} {conf*100:.1f}%, var(--track) 0)">
        <div class="ring-inner"><div class="ring-val" style="color:{color}">{conf*100:.1f}%</div><div class="ring-lab">confidence</div></div>
      </div>
      <span class="pill" style="background:{color}1F;color:{color};border:1px solid {color}55">{label}</span>
      <div class="result-msg">{msg}</div>
      <div class="bars">
        <div class="bar-top"><span>Normal</span><span>{normal_p*100:.1f}%</span></div>
        <div class="bar"><span style="width:{normal_p*100:.1f}%;background:{P["ok"]}"></span></div>
        <div class="bar-top"><span>Pneumonia</span><span>{pneu_p*100:.1f}%</span></div>
        <div class="bar"><span style="width:{pneu_p*100:.1f}%;background:{P["danger"]}"></span></div>
      </div>
      <div class="steps-title">Suggested next steps</div>
      <ul class="steps">{items}</ul>
    </div>''')