
import streamlit as st
import datetime
from generator import (
    generate_instagram_captions,
    generate_youtube_titles,
    generate_linkedin_posts,
    generate_all,
    generate_viral_hooks,
    engagement_score,
    format_output_for_file,
)

st.set_page_config(page_title="AI Content Generator Pro", page_icon="⚡", layout="wide", initial_sidebar_state="expanded")

# ── SVG Icons ──────────────────────────────────────────────────
IG_ICON  = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" style="vertical-align:middle;margin-right:6px"><rect width="24" height="24" rx="6" fill="url(#ig)"/><circle cx="12" cy="12" r="4" stroke="white" stroke-width="1.8"/><circle cx="17.5" cy="6.5" r="1.2" fill="white"/><defs><radialGradient id="ig" cx="30%" cy="100%" r="120%"><stop offset="0%" stop-color="#f09433"/><stop offset="25%" stop-color="#e6683c"/><stop offset="50%" stop-color="#dc2743"/><stop offset="75%" stop-color="#cc2366"/><stop offset="100%" stop-color="#bc1888"/></radialGradient></defs></svg>'
YT_ICON  = '<svg width="16" height="16" viewBox="0 0 24 24" style="vertical-align:middle;margin-right:6px"><rect width="24" height="24" rx="5" fill="#FF0000"/><polygon points="10,8 10,16 16,12" fill="white"/></svg>'
LI_ICON  = '<svg width="16" height="16" viewBox="0 0 24 24" style="vertical-align:middle;margin-right:6px"><rect width="24" height="24" rx="4" fill="#0A66C2"/><text x="4" y="18" font-size="13" font-weight="bold" fill="white" font-family="Arial">in</text></svg>'

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
*,[class*="css"]{font-family:'Inter',sans-serif!important}
.stApp{background:#080808!important;color:#f0f0f0!important}
[data-testid="stSidebar"]{background:#0f0f0f!important;border-right:1px solid #1e1e1e!important}
[data-testid="stSidebar"] *{color:#c8c8c8!important}
[data-testid="stSidebar"] .stSelectbox>div>div,
[data-testid="stSidebar"] .stTextInput>div>div>input{background:#1a1a1a!important;border:1px solid #252525!important;color:#f0f0f0!important;border-radius:8px!important}

/* Hero */
.hero-wrap{text-align:center;padding:2.4rem 0 1.4rem;border-bottom:1px solid #1a1a1a;margin-bottom:1.8rem}
.hero-title{font-size:2.5rem;font-weight:800;letter-spacing:-1px;color:#fff;margin:0}
.hero-title span{color:#3b82f6}
.hero-sub{color:#444;font-size:0.92rem;margin-top:.4rem}
.badge{display:inline-flex;align-items:center;background:#121212;border:1px solid #222;color:#777;font-size:.68rem;font-weight:600;letter-spacing:.07em;padding:3px 10px;border-radius:20px;margin:.5rem 3px 0;text-transform:uppercase}

/* Tabs */
div[data-testid="stTabs"] button{color:#444!important;font-size:.84rem!important;font-weight:500!important;padding:.55rem 1.1rem!important;border-radius:0!important;transition:color .2s!important}
div[data-testid="stTabs"] button:hover{color:#aaa!important}
div[data-testid="stTabs"] button[aria-selected="true"]{color:#fff!important;border-bottom:2px solid #3b82f6!important;font-weight:600!important}

/* Cards */
.card{background:#101010;border:1px solid #1e1e1e;border-radius:12px;padding:1.3rem 1.5rem;margin-bottom:.9rem;color:#ddd;line-height:1.85;white-space:pre-line;font-size:.92rem;transition:border-color .2s}
.card:hover{border-color:#2a2a2a}
.card-li{border-left:3px solid #0A66C2}
.card-yt{border-left:3px solid #FF0000}
.card-ig{border-left:3px solid #dc2743}
.card-hook{border-left:3px solid #22c55e}
.card-hdr{display:flex;justify-content:space-between;align-items:center;margin-bottom:.75rem}
.card-num{font-size:.68rem;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#333}
.card-num-accent{color:#3b82f6!important}

/* Score bar */
.score-wrap{display:flex;align-items:center;gap:8px;margin-bottom:1rem}
.score-lbl{font-size:.73rem;color:#444;font-weight:500}
.score-bg{flex:1;height:3px;background:#1e1e1e;border-radius:2px;overflow:hidden}
.score-fill{height:100%;border-radius:2px;background:linear-gradient(90deg,#3b82f6,#22c55e)}
.score-val{font-size:.76rem;font-weight:700;color:#22c55e}

/* Section label */
.sec-lbl{font-size:.68rem;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#3b82f6;margin-bottom:.75rem;margin-top:.5rem;display:flex;align-items:center}

/* Sidebar label */
.sb-lbl{font-size:.68rem;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#3b82f6!important;margin-bottom:4px;margin-top:12px}

/* History */
.hist-item{display:flex;align-items:center;gap:8px;padding:.5rem .75rem;border-radius:8px;background:#111;border:1px solid #1a1a1a;margin-bottom:5px;font-size:.78rem;color:#555}
.hist-dot{width:5px;height:5px;border-radius:50%;background:#3b82f6;flex-shrink:0}
.hist-type{color:#ddd;font-weight:600}

/* Chip */
.chip{display:inline-block;font-size:.63rem;font-weight:700;letter-spacing:.07em;text-transform:uppercase;padding:2px 8px;border-radius:20px;background:#151515;color:#22c55e;border:1px solid #222}

/* Buttons */
.stButton>button{background:#3b82f6!important;color:#fff!important;border:none!important;border-radius:8px!important;font-weight:600!important;font-size:.83rem!important;padding:.5rem 1.2rem!important;letter-spacing:.01em!important;transition:background .18s,transform .1s!important}
.stButton>button:hover{background:#2563eb!important;transform:translateY(-1px)!important}
.stButton>button:active{transform:translateY(0)!important}
.stDownloadButton>button{background:#0f0f0f!important;border:1px solid #222!important;color:#888!important;border-radius:8px!important;font-size:.8rem!important;transition:border-color .2s,color .2s!important}
.stDownloadButton>button:hover{border-color:#3b82f6!important;color:#fff!important}

/* Inputs */
.stTextArea textarea,.stTextInput input{background:#0f0f0f!important;border:1px solid #1e1e1e!important;border-radius:8px!important;color:#ddd!important;font-size:.87rem!important}
.stTextArea textarea:focus,.stTextInput input:focus{border-color:#3b82f6!important;box-shadow:0 0 0 2px rgba(59,130,246,.12)!important}
.stSelectbox>div>div{background:#0f0f0f!important;border:1px solid #1e1e1e!important;border-radius:8px!important}

/* Logo area */
.logo-top{display:flex;align-items:center;gap:10px;padding:.6rem .2rem 1rem}
.logo-name{font-size:.85rem;font-weight:700;color:#fff;letter-spacing:.01em}
.logo-sub{font-size:.65rem;color:#3b82f6;letter-spacing:.06em;text-transform:uppercase}

hr{border-color:#1a1a1a!important}
.footer{text-align:center;color:#222;font-size:.73rem;margin-top:3rem;padding-top:1.2rem;border-top:1px solid #151515}
@media(max-width:768px){.hero-title{font-size:1.7rem}}
</style>
""", unsafe_allow_html=True)

# ── Session state ─────────────────────────────────────────────
for k, v in [("history", []), ("last_results", {}), ("regen_count", 0)]:
    if k not in st.session_state:
        st.session_state[k] = v

# ── Sidebar ───────────────────────────────────────────────────
with st.sidebar:
    # Logo top-left
    try:
        st.image("logo.png", width=160)
    except Exception:
        st.markdown('<div class="logo-name">Leon Knight</div>', unsafe_allow_html=True)

    st.markdown("---")
    st.markdown('<div class="sb-lbl">Tone</div>', unsafe_allow_html=True)
    tone = st.selectbox("tone", ["Professional","Casual","Funny","Motivational","Storytelling"], label_visibility="collapsed")

    st.markdown('<div class="sb-lbl">Length</div>', unsafe_allow_html=True)
    length = st.selectbox("length", ["Short","Medium","Long"], index=1, label_visibility="collapsed")

    st.markdown('<div class="sb-lbl">Niche</div>', unsafe_allow_html=True)
    niche = st.selectbox("niche", ["Fitness","Business","Technology","Education","Motivation"], label_visibility="collapsed")

    st.markdown("---")
    st.markdown('<div class="sb-lbl">Topic</div>', unsafe_allow_html=True)
    topic = st.text_input("topic", placeholder="e.g. AI, fitness, leadership...", label_visibility="collapsed")

    st.markdown("---")
    if st.session_state.history:
        st.markdown('<div class="sb-lbl">Recent</div>', unsafe_allow_html=True)
        for e in st.session_state.history[:5]:
            st.markdown(
                f'<div class="hist-item"><div class="hist-dot"></div>'
                f'<span class="hist-type">{e["type"]}</span>'
                f'<span style="color:#444;margin-left:4px">· {e["topic"]}</span>'
                f'<span style="margin-left:auto;font-size:.68rem;color:#333">{e["time"]}</span></div>',
                unsafe_allow_html=True
            )
        st.markdown("")
        if st.button("Clear History", use_container_width=True):
            st.session_state.history = []
            st.session_state.last_results = {}
            st.session_state.regen_count = 0
            st.rerun()

    if st.session_state.regen_count > 0:
        st.caption(f"Regenerated {st.session_state.regen_count}× this session")

# ── Helpers ───────────────────────────────────────────────────
def validate():
    if not topic.strip():
        st.warning("Enter a topic in the sidebar first.")
        return False
    return True

def save_hist(ctype, data):
    st.session_state.history.insert(0, {
        "time": datetime.datetime.now().strftime("%H:%M"),
        "type": ctype, "topic": topic.title()[:18], "data": data
    })
    if len(st.session_state.history) > 15:
        st.session_state.history = st.session_state.history[:15]

def btns(key):
    c1, c2, c3 = st.columns([2,2,4])
    with c1: g = st.button("Generate",   key=f"gen_{key}",   use_container_width=True)
    with c2: r = st.button("Regenerate", key=f"regen_{key}", use_container_width=True)
    return g, r

def score_bar(sc):
    st.markdown(
        f'<div class="score-wrap"><span class="score-lbl">Engagement Score</span>'
        f'<div class="score-bg"><div class="score-fill" style="width:{sc}%"></div></div>'
        f'<span class="score-val">{sc}/100</span></div>', unsafe_allow_html=True)

def copy_box(text, key, h=110):
    st.text_area("", value=text, height=h, key=key, label_visibility="collapsed")

# ── Hero ──────────────────────────────────────────────────────
st.markdown(f"""
<div class="hero-wrap">
  <div class="hero-title">AI Content <span>Generator Pro</span></div>
  <div class="hero-sub">Generate scroll-stopping content for every platform — no API, free forever</div>
  <div style="margin-top:.8rem">
    <span class="badge">{IG_ICON}Instagram</span>
    <span class="badge">{YT_ICON}YouTube</span>
    <span class="badge">{LI_ICON}LinkedIn</span>
    <span class="badge" style="color:#22c55e">Viral Hooks</span>
  </div>
</div>
""", unsafe_allow_html=True)

# ── Tabs ──────────────────────────────────────────────────────
tab_ig, tab_yt, tab_li, tab_hook, tab_all = st.tabs([
    "Instagram", "YouTube", "LinkedIn", "Viral Hooks", "Generate All"
])

# ── Instagram ─────────────────────────────────────────────────
with tab_ig:
    st.markdown(f'<div style="display:flex;align-items:center;gap:8px;margin-bottom:.3rem"><span>{IG_ICON}</span><strong style="font-size:1.1rem">Instagram Caption Generator</strong></div>', unsafe_allow_html=True)
    st.caption("3 unique captions with hashtags — regenerate for fresh variations.")
    gen, regen = btns("ig")
    if gen or regen:
        if validate():
            if regen: st.session_state.regen_count += 1
            with st.spinner("Writing captions..."):
                caps = generate_instagram_captions(topic.strip(), tone, length, niche, count=3)
                sc   = engagement_score("instagram", tone, length)
                st.session_state.last_results.update({"instagram": caps, "ig_sc": sc})
                save_hist("Instagram", caps)
    if "instagram" in st.session_state.last_results:
        caps = st.session_state.last_results["instagram"]
        st.markdown("---")
        score_bar(st.session_state.last_results.get("ig_sc", 82))
        st.markdown(f'<div class="sec-lbl">{IG_ICON} Your Captions</div>', unsafe_allow_html=True)
        for i, cap in enumerate(caps, 1):
            st.markdown(f'<div class="card card-ig"><div class="card-hdr"><span class="card-num card-num-accent">Caption {i}</span></div>{cap}</div>', unsafe_allow_html=True)
            copy_box(cap, f"ig_cp_{i}", 120)
        dl = "\n\n".join([f"CAPTION {i+1}:\n{c}" for i,c in enumerate(caps)])
        st.download_button("Download (.txt)", dl, file_name=f"instagram_{topic.replace(' ','_')}.txt", mime="text/plain", use_container_width=True)

# ── YouTube ───────────────────────────────────────────────────
with tab_yt:
    st.markdown(f'<div style="display:flex;align-items:center;gap:8px;margin-bottom:.3rem"><span>{YT_ICON}</span><strong style="font-size:1.1rem">YouTube Title Generator</strong></div>', unsafe_allow_html=True)
    st.caption("3 high-CTR titles proven to get clicks.")
    gen, regen = btns("yt")
    if gen or regen:
        if validate():
            if regen: st.session_state.regen_count += 1
            with st.spinner("Crafting titles..."):
                titles = generate_youtube_titles(topic.strip(), tone, length, niche, count=3)
                sc     = engagement_score("youtube", tone, length)
                st.session_state.last_results.update({"youtube": titles, "yt_sc": sc})
                save_hist("YouTube", titles)
    if "youtube" in st.session_state.last_results:
        titles = st.session_state.last_results["youtube"]
        st.markdown("---")
        score_bar(st.session_state.last_results.get("yt_sc", 78))
        st.markdown(f'<div class="sec-lbl">{YT_ICON} Your Titles</div>', unsafe_allow_html=True)
        for i, t in enumerate(titles, 1):
            st.markdown(f'<div class="card card-yt"><div class="card-hdr"><span class="card-num">#{i}</span></div>{t}</div>', unsafe_allow_html=True)
        copy_box("\n".join([f"{i+1}. {t}" for i,t in enumerate(titles)]), "yt_cp", 90)
        st.download_button("Download (.txt)", "\n".join(titles), file_name=f"youtube_{topic.replace(' ','_')}.txt", mime="text/plain", use_container_width=True)

# ── LinkedIn ──────────────────────────────────────────────────
with tab_li:
    st.markdown(f'<div style="display:flex;align-items:center;gap:8px;margin-bottom:.3rem"><span>{LI_ICON}</span><strong style="font-size:1.1rem">LinkedIn Post Generator</strong></div>', unsafe_allow_html=True)
    st.caption("2 human-written posts — professional, natural, never robotic.")
    gen, regen = btns("li")
    if gen or regen:
        if validate():
            if regen: st.session_state.regen_count += 1
            with st.spinner("Writing posts..."):
                posts = generate_linkedin_posts(topic.strip(), tone, length, niche, count=2)
                sc    = engagement_score("linkedin", tone, length)
                st.session_state.last_results.update({"linkedin": posts, "li_sc": sc})
                save_hist("LinkedIn", posts)
    if "linkedin" in st.session_state.last_results:
        posts = st.session_state.last_results["linkedin"]
        st.markdown("---")
        score_bar(st.session_state.last_results.get("li_sc", 75))
        st.markdown(f'<div class="sec-lbl">{LI_ICON} Your Posts</div>', unsafe_allow_html=True)
        for i, post in enumerate(posts, 1):
            st.markdown(f'<div class="card card-li"><div class="card-hdr"><span class="card-num card-num-accent">Post {i}</span></div>{post}</div>', unsafe_allow_html=True)
            copy_box(post, f"li_cp_{i}", 180)
        combined = ("\n\n"+"—"*40+"\n\n").join(posts)
        st.download_button("Download (.txt)", combined, file_name=f"linkedin_{topic.replace(' ','_')}.txt", mime="text/plain", use_container_width=True)
        st.info("Paste directly into LinkedIn. Regenerate for fresh ideas.")

# ── Viral Hooks ───────────────────────────────────────────────
with tab_hook:
    st.markdown('<strong style="font-size:1.1rem">Viral Hook Generator</strong>', unsafe_allow_html=True)
    st.caption("5 attention-grabbing hooks across different psychological triggers.")
    gen, regen = btns("hook")
    if gen or regen:
        if validate():
            if regen: st.session_state.regen_count += 1
            with st.spinner("Generating viral hooks..."):
                hooks = generate_viral_hooks(topic.strip(), count=5)
                st.session_state.last_results["hooks"] = hooks
                save_hist("Viral Hooks", hooks)
    if "hooks" in st.session_state.last_results:
        hooks = st.session_state.last_results["hooks"]
        st.markdown("---")
        st.markdown('<div class="sec-lbl">Your Viral Hooks</div>', unsafe_allow_html=True)
        all_txt = ""
        for h in hooks:
            col = "#22c55e" if h["score"]>=85 else "#f59e0b" if h["score"]>=75 else "#ef4444"
            st.markdown(
                f'<div class="card card-hook"><div class="card-hdr">'
                f'<span class="chip">{h["category"]}</span>'
                f'<span style="font-size:.76rem;font-weight:700;color:{col}">{h["score"]}/100</span>'
                f'</div>{h["hook"]}</div>', unsafe_allow_html=True)
            all_txt += f'[{h["category"]}] Score:{h["score"]}/100\n{h["hook"]}\n\n'
        copy_box(all_txt.strip(), "hook_cp", 160)
        st.download_button("Download (.txt)", all_txt, file_name=f"viral_hooks_{topic.replace(' ','_')}.txt", mime="text/plain", use_container_width=True)

# ── Generate All ──────────────────────────────────────────────
with tab_all:
    st.markdown('<strong style="font-size:1.1rem">Generate All Platforms at Once</strong>', unsafe_allow_html=True)
    st.caption("3 captions + 3 titles + 2 LinkedIn posts in one click.")
    c1, c2 = st.columns([3,1])
    with c1: ga = st.button("Generate All", key="gen_all", use_container_width=True)
    with c2: ra = st.button("Regenerate",   key="regen_all", use_container_width=True)
    if ga or ra:
        if validate():
            if ra: st.session_state.regen_count += 1
            with st.spinner("Generating all content..."):
                res = generate_all(topic.strip(), tone, length, niche)
                st.session_state.last_results.update(res)
                save_hist("All", res)
    if all(k in st.session_state.last_results for k in ["instagram","youtube","linkedin"]):
        st.markdown("---")
        st.markdown(f'<div class="sec-lbl">{IG_ICON} Instagram Captions</div>', unsafe_allow_html=True)
        for i,c in enumerate(st.session_state.last_results["instagram"],1):
            st.markdown(f'<div class="card card-ig"><span class="card-num card-num-accent">Caption {i}</span><br><br>{c}</div>', unsafe_allow_html=True)

        st.markdown(f'<div class="sec-lbl">{YT_ICON} YouTube Titles</div>', unsafe_allow_html=True)
        for i,t in enumerate(st.session_state.last_results["youtube"],1):
            st.markdown(f'<div class="card card-yt"><span class="card-num">#{i}</span>&nbsp;&nbsp;{t}</div>', unsafe_allow_html=True)

        st.markdown(f'<div class="sec-lbl">{LI_ICON} LinkedIn Posts</div>', unsafe_allow_html=True)
        for i,p in enumerate(st.session_state.last_results["linkedin"],1):
            st.markdown(f'<div class="card card-li"><span class="card-num card-num-accent">Post {i}</span><br><br>{p}</div>', unsafe_allow_html=True)

        all_text = format_output_for_file(topic, tone, length, niche, st.session_state.last_results)
        st.markdown("---")
        st.download_button("Download All (.txt)", all_text, file_name=f"all_{topic.replace(' ','_')}.txt", mime="text/plain", use_container_width=True)

st.markdown('<div class="footer">AI Content Generator Pro · Built by Leon Knight · No paid APIs · Free forever</div>', unsafe_allow_html=True)
