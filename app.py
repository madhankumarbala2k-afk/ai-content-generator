
import streamlit as st
import datetime
import html
from generator import (
    generate_instagram_captions,
    generate_youtube_titles,
    generate_linkedin_posts,
    generate_all,
    generate_viral_hooks,
    engagement_score,
    format_output_for_file,
)

st.set_page_config(
    page_title="AI Content Generator Pro",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── SVG Icons ──────────────────────────────────────────────────
IG_ICON = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" style="vertical-align:middle;margin-right:7px"><rect width="24" height="24" rx="6" fill="url(#ig)"/><circle cx="12" cy="12" r="4" stroke="white" stroke-width="1.8"/><circle cx="17.5" cy="6.5" r="1.2" fill="white"/><defs><radialGradient id="ig" cx="30%" cy="100%" r="120%"><stop offset="0%" stop-color="#f09433"/><stop offset="25%" stop-color="#e6683c"/><stop offset="50%" stop-color="#dc2743"/><stop offset="75%" stop-color="#cc2366"/><stop offset="100%" stop-color="#bc1888"/></radialGradient></defs></svg>'
YT_ICON = '<svg width="18" height="18" viewBox="0 0 24 24" style="vertical-align:middle;margin-right:7px"><rect width="24" height="24" rx="5" fill="#FF0000"/><polygon points="10,8 10,16 16,12" fill="white"/></svg>'
LI_ICON = '<svg width="18" height="18" viewBox="0 0 24 24" style="vertical-align:middle;margin-right:7px"><rect width="24" height="24" rx="4" fill="#0A66C2"/><text x="4" y="18" font-size="13" font-weight="bold" fill="white" font-family="Arial">in</text></svg>'

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

*, [class*="css"] { font-family: 'Inter', sans-serif !important; }

/* ── Base ── */
.stApp { background: #060608 !important; color: #e8e8e8 !important; }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
  background: #0c0c10 !important;
  border-right: 1px solid #1c1c24 !important;
}
[data-testid="stSidebar"] * { color: #b0b0c0 !important; }
[data-testid="stSidebar"] .stSelectbox > div > div,
[data-testid="stSidebar"] .stTextInput > div > div > input {
  background: #16161e !important;
  border: 1px solid #242432 !important;
  color: #e8e8e8 !important;
  border-radius: 10px !important;
}

/* ── How-to banner ── */
.how-to-box {
  background: linear-gradient(135deg, #0f1520 0%, #101828 100%);
  border: 1px solid #1e2d45;
  border-radius: 14px;
  padding: 1.2rem 1.5rem;
  margin-bottom: 1.6rem;
}
.how-to-title {
  font-size: .78rem;
  font-weight: 700;
  letter-spacing: .12em;
  text-transform: uppercase;
  color: #3b82f6;
  margin-bottom: .7rem;
}
.how-to-step {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  margin-bottom: .55rem;
}
.step-num {
  min-width: 22px;
  height: 22px;
  border-radius: 50%;
  background: #3b82f6;
  color: #fff;
  font-size: .65rem;
  font-weight: 700;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  margin-top: 1px;
}
.step-txt { font-size: .82rem; color: #9098b0; line-height: 1.5; }
.step-txt strong { color: #c8d0e0; font-weight: 600; }

/* ── Hero ── */
.hero-wrap {
  text-align: center;
  padding: 2.2rem 0 1.4rem;
  border-bottom: 1px solid #141420;
  margin-bottom: 1.6rem;
}
.hero-title {
  font-size: 2.4rem;
  font-weight: 800;
  letter-spacing: -1px;
  color: #fff;
  margin: 0;
}
.hero-title span { color: #3b82f6; }
.hero-sub {
  color: #40405a;
  font-size: .9rem;
  margin-top: .4rem;
}
.badge {
  display: inline-flex;
  align-items: center;
  background: #0f0f18;
  border: 1px solid #1e1e2e;
  color: #60607a;
  font-size: .66rem;
  font-weight: 600;
  letter-spacing: .08em;
  padding: 3px 11px;
  border-radius: 20px;
  margin: .5rem 3px 0;
  text-transform: uppercase;
}

/* ── Tabs ── */
div[data-testid="stTabs"] button {
  color: #383850 !important;
  font-size: .83rem !important;
  font-weight: 500 !important;
  padding: .5rem 1rem !important;
  border-radius: 0 !important;
  transition: color .2s !important;
}
div[data-testid="stTabs"] button:hover { color: #8888aa !important; }
div[data-testid="stTabs"] button[aria-selected="true"] {
  color: #fff !important;
  border-bottom: 2px solid #3b82f6 !important;
  font-weight: 700 !important;
}

/* ── Cards ── */
.card {
  background: #0e0e18;
  border: 1px solid #1c1c2c;
  border-radius: 13px;
  padding: 1.25rem 1.5rem;
  margin-bottom: .85rem;
  color: #d0d0e0;
  line-height: 1.9;
  white-space: pre-line;
  font-size: .9rem;
  transition: border-color .2s, transform .15s;
}
.card:hover { border-color: #282840; transform: translateY(-1px); }
.card-li   { border-left: 3px solid #0A66C2; }
.card-yt   { border-left: 3px solid #FF0000; }
.card-ig   { border-left: 3px solid #dc2743; }
.card-hook { border-left: 3px solid #22c55e; }
.card-hdr  {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: .7rem;
}
.card-num { font-size: .65rem; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; color: #2a2a40; }
.card-num-accent { color: #3b82f6 !important; }

/* ── Score bar ── */
.score-wrap {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 1rem;
  background: #0e0e18;
  border: 1px solid #1c1c2c;
  border-radius: 10px;
  padding: .75rem 1rem;
}
.score-lbl { font-size: .75rem; color: #50507a; font-weight: 600; white-space: nowrap; }
.score-bg  { flex: 1; height: 4px; background: #1c1c2c; border-radius: 3px; overflow: hidden; }
.score-fill { height: 100%; border-radius: 3px; background: linear-gradient(90deg, #3b82f6, #22c55e); transition: width .6s ease; }
.score-val { font-size: .8rem; font-weight: 700; color: #22c55e; white-space: nowrap; }

/* ── Section label ── */
.sec-lbl {
  font-size: .67rem;
  font-weight: 700;
  letter-spacing: .14em;
  text-transform: uppercase;
  color: #3b82f6;
  margin-bottom: .75rem;
  margin-top: .4rem;
  display: flex;
  align-items: center;
}

/* ── Sidebar label ── */
.sb-lbl {
  font-size: .65rem;
  font-weight: 700;
  letter-spacing: .1em;
  text-transform: uppercase;
  color: #3b82f6 !important;
  margin-bottom: 4px;
  margin-top: 14px;
  display: block;
}

/* ── Topic highlight box in sidebar ── */
.topic-highlight {
  background: #0f1520;
  border: 1.5px solid #1e3a5f;
  border-radius: 10px;
  padding: .6rem .8rem;
  margin-bottom: .5rem;
  font-size: .75rem;
  color: #5a8fc8;
}

/* ── Empty state ── */
.empty-state {
  text-align: center;
  padding: 2.5rem 1rem;
  color: #282838;
}
.empty-icon { font-size: 2.5rem; margin-bottom: .7rem; }
.empty-title { font-size: 1rem; font-weight: 600; color: #303050; margin-bottom: .4rem; }
.empty-sub { font-size: .8rem; color: #222232; }

/* ── History ── */
.hist-item {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: .45rem .7rem;
  border-radius: 8px;
  background: #0e0e18;
  border: 1px solid #161626;
  margin-bottom: 4px;
  font-size: .76rem;
  color: #444460;
}
.hist-dot { width: 5px; height: 5px; border-radius: 50%; background: #3b82f6; flex-shrink: 0; }
.hist-type { color: #c8c8e0; font-weight: 600; }

/* ── Chip ── */
.chip {
  display: inline-block;
  font-size: .62rem;
  font-weight: 700;
  letter-spacing: .07em;
  text-transform: uppercase;
  padding: 2px 9px;
  border-radius: 20px;
  background: #12121e;
  color: #22c55e;
  border: 1px solid #1e2e1e;
}

/* ── Buttons ── */
.stButton > button {
  background: #3b82f6 !important;
  color: #fff !important;
  border: none !important;
  border-radius: 9px !important;
  font-weight: 600 !important;
  font-size: .82rem !important;
  padding: .52rem 1.2rem !important;
  letter-spacing: .01em !important;
  transition: background .18s, transform .12s !important;
}
.stButton > button:hover { background: #2563eb !important; transform: translateY(-1px) !important; }
.stButton > button:active { transform: translateY(0) !important; }

.stDownloadButton > button {
  background: #0e0e18 !important;
  border: 1px solid #1c1c2c !important;
  color: #606080 !important;
  border-radius: 9px !important;
  font-size: .78rem !important;
  transition: border-color .2s, color .2s !important;
}
.stDownloadButton > button:hover { border-color: #3b82f6 !important; color: #fff !important; }

/* ── Inputs ── */
.stTextArea textarea, .stTextInput input {
  background: #0e0e18 !important;
  border: 1px solid #1c1c2c !important;
  border-radius: 9px !important;
  color: #d0d0e0 !important;
  font-size: .86rem !important;
}
.stTextArea textarea:focus, .stTextInput input:focus {
  border-color: #3b82f6 !important;
  box-shadow: 0 0 0 3px rgba(59,130,246,.1) !important;
}
.stSelectbox > div > div {
  background: #0e0e18 !important;
  border: 1px solid #1c1c2c !important;
  border-radius: 9px !important;
}

/* ── Alert info tweak ── */
.stAlert { border-radius: 10px !important; }

/* ── Divider ── */
hr { border-color: #141420 !important; }

/* ── Footer ── */
.footer {
  text-align: center;
  color: #1e1e2e;
  font-size: .72rem;
  margin-top: 3rem;
  padding-top: 1.2rem;
  border-top: 1px solid #101018;
}

/* ── Copy tip ── */
.copy-tip {
  font-size: .72rem;
  color: #303050;
  margin-top: -.3rem;
  margin-bottom: .5rem;
}

@media (max-width: 768px) { .hero-title { font-size: 1.6rem; } }
</style>
""", unsafe_allow_html=True)

# ── Session state ──────────────────────────────────────────────
for k, v in [("history", []), ("last_results", {}), ("regen_count", 0)]:
    if k not in st.session_state:
        st.session_state[k] = v

# ── Sidebar ───────────────────────────────────────────────────
with st.sidebar:
    try:
        st.image("logo.png", width=150)
    except Exception:
        st.markdown("### ⚡ AI Content Pro")

    st.markdown("---")

    # ── STEP 1: Topic ──
    st.markdown('<span class="sb-lbl">✏️ Step 1 — Enter Your Topic</span>', unsafe_allow_html=True)
    st.markdown(
        '<div class="topic-highlight">Type any subject — e.g. <strong>AI tools</strong>, <strong>fitness</strong>, <strong>crypto</strong>, <strong>marketing</strong></div>',
        unsafe_allow_html=True
    )
    topic = st.text_input(
        "topic",
        placeholder="e.g. morning routine, AI, crypto...",
        label_visibility="collapsed",
        key="topic_input"
    )

    st.markdown("---")

    # ── STEP 2: Customize ──
    st.markdown('<span class="sb-lbl">🎛️ Step 2 — Customize Style</span>', unsafe_allow_html=True)

    st.markdown('<span class="sb-lbl" style="margin-top:8px">Tone</span>', unsafe_allow_html=True)
    tone = st.selectbox(
        "tone",
        ["Professional", "Casual", "Funny", "Motivational", "Storytelling"],
        label_visibility="collapsed",
        help="Choose the writing style for your content"
    )

    st.markdown('<span class="sb-lbl">Length</span>', unsafe_allow_html=True)
    length = st.selectbox(
        "length",
        ["Short", "Medium", "Long"],
        index=1,
        label_visibility="collapsed",
        help="Short = quick punch | Medium = balanced | Long = detailed"
    )

    st.markdown('<span class="sb-lbl">Your Niche</span>', unsafe_allow_html=True)
    niche = st.selectbox(
        "niche",
        ["Fitness", "Business", "Technology", "Education", "Motivation"],
        label_visibility="collapsed",
        help="Pick your content category for relevant hashtags"
    )

    st.markdown("---")

    # ── STEP 3: Generate ──
    st.markdown('<span class="sb-lbl">🚀 Step 3 — Pick a Tab & Generate!</span>', unsafe_allow_html=True)
    st.caption("Choose Instagram / YouTube / LinkedIn tab above and hit **Generate**.")

    st.markdown("---")

    # ── History ──
    if st.session_state.history:
        st.markdown('<span class="sb-lbl">🕐 Recent Generations</span>', unsafe_allow_html=True)
        for e in st.session_state.history[:5]:
            st.markdown(
                f'<div class="hist-item"><div class="hist-dot"></div>'
                f'<span class="hist-type">{html.escape(e["type"])}</span>'
                f'<span style="color:#333344;margin-left:4px">· {html.escape(e["topic"])}</span>'
                f'<span style="margin-left:auto;font-size:.66rem;color:#252535">{e["time"]}</span></div>',
                unsafe_allow_html=True
            )
        st.markdown("")
        if st.button("🗑️ Clear History", use_container_width=True):
            st.session_state.history = []
            st.session_state.last_results = {}
            st.session_state.regen_count = 0
            st.rerun()

    if st.session_state.regen_count > 0:
        st.caption(f"♻️ Regenerated {st.session_state.regen_count}× this session")

# ── Helpers ───────────────────────────────────────────────────
def validate():
    if not topic.strip():
        st.error("⚠️ **Topic is empty!**  \nType your topic in the sidebar (Step 1) before generating.", icon="⚠️")
        return False
    return True

def save_hist(ctype, data):
    st.session_state.history.insert(0, {
        "time": datetime.datetime.now().strftime("%H:%M"),
        "type": ctype,
        "topic": topic.title()[:18],
        "data": data,
    })
    if len(st.session_state.history) > 15:
        st.session_state.history = st.session_state.history[:15]

def btns(key, gen_label="⚡ Generate", regen_label="♻️ Regenerate"):
    c1, c2, c3 = st.columns([2, 2, 4])
    with c1:
        g = st.button(gen_label, key=f"gen_{key}", use_container_width=True)
    with c2:
        r = st.button(regen_label, key=f"regen_{key}", use_container_width=True,
                      disabled=(key not in [k.replace("_sc","") for k in st.session_state.last_results]))
    return g, r

def score_bar(sc):
    st.markdown(
        f'<div class="score-wrap">'
        f'<span class="score-lbl">📊 Engagement Score</span>'
        f'<div class="score-bg"><div class="score-fill" style="width:{sc}%"></div></div>'
        f'<span class="score-val">{sc}/100</span>'
        f'</div>',
        unsafe_allow_html=True
    )

def copy_box(text, key, h=110):
    st.markdown('<p class="copy-tip">👆 Click the box below to select and copy</p>', unsafe_allow_html=True)
    st.text_area("", value=text, height=h, key=key, label_visibility="collapsed")

def empty_state(icon, title, sub):
    st.markdown(
        f'<div class="empty-state">'
        f'<div class="empty-icon">{icon}</div>'
        f'<div class="empty-title">{title}</div>'
        f'<div class="empty-sub">{sub}</div>'
        f'</div>',
        unsafe_allow_html=True
    )

def safe_card(content, css_class, label, label_class="card-num"):
    safe_content = html.escape(content).replace("\n", "<br>")
    st.markdown(
        f'<div class="card {css_class}">'
        f'<div class="card-hdr"><span class="{label_class}">{label}</span></div>'
        f'{safe_content}'
        f'</div>',
        unsafe_allow_html=True
    )

# ── Hero ──────────────────────────────────────────────────────
st.markdown(f"""
<div class="hero-wrap">
  <div class="hero-title">AI Content <span>Generator Pro</span></div>
  <div class="hero-sub">Generate scroll-stopping content for every platform — no API key needed, free forever</div>
  <div style="margin-top:.9rem">
    <span class="badge">{IG_ICON}Instagram</span>
    <span class="badge">{YT_ICON}YouTube</span>
    <span class="badge">{LI_ICON}LinkedIn</span>
    <span class="badge" style="color:#22c55e;border-color:#1a2e1a">🔥 Viral Hooks</span>
  </div>
</div>
""", unsafe_allow_html=True)

# ── How To Use Banner ─────────────────────────────────────────
with st.expander("📖 How to use this app — click to read", expanded=False):
    st.markdown("""
    <div class="how-to-box">
      <div class="how-to-title">3 Simple Steps</div>
      <div class="how-to-step">
        <div class="step-num">1</div>
        <div class="step-txt"><strong>Enter your topic</strong> in the left sidebar — e.g. "morning routine", "AI tools", "crypto investing"</div>
      </div>
      <div class="how-to-step">
        <div class="step-num">2</div>
        <div class="step-txt"><strong>Choose your style</strong> — pick Tone (Professional, Casual, Funny...), Length, and Niche</div>
      </div>
      <div class="how-to-step">
        <div class="step-num">3</div>
        <div class="step-txt"><strong>Click a tab</strong> (Instagram / YouTube / LinkedIn) and hit <strong>⚡ Generate</strong> — your content appears instantly!</div>
      </div>
      <div class="how-to-step">
        <div class="step-num">✓</div>
        <div class="step-txt">Copy content from the text box below each result, or <strong>Download as .txt</strong> file</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

# ── Tabs ──────────────────────────────────────────────────────
tab_ig, tab_yt, tab_li, tab_hook, tab_all = st.tabs([
    "📸 Instagram", "🎬 YouTube", "💼 LinkedIn", "🔥 Viral Hooks", "⚡ Generate All"
])

# ── Instagram ─────────────────────────────────────────────────
with tab_ig:
    st.markdown(
        f'<div style="display:flex;align-items:center;gap:8px;margin-bottom:.2rem">'
        f'{IG_ICON}<strong style="font-size:1.05rem;color:#fff">Instagram Caption Generator</strong></div>',
        unsafe_allow_html=True
    )
    st.caption("Creates **3 unique captions** with hashtags. Use Regenerate to get fresh variations.")
    st.markdown("")

    gen, regen = btns("ig")
    if gen or regen:
        if validate():
            if regen:
                st.session_state.regen_count += 1
            with st.spinner("✍️ Writing captions..."):
                caps = generate_instagram_captions(topic.strip(), tone, length, niche, count=3)
                sc = engagement_score("instagram", tone, length)
                st.session_state.last_results.update({"instagram": caps, "ig_sc": sc})
                save_hist("Instagram", caps)

    if "instagram" in st.session_state.last_results:
        caps = st.session_state.last_results["instagram"]
        st.markdown("---")
        score_bar(st.session_state.last_results.get("ig_sc", 82))
        st.markdown(f'<div class="sec-lbl">{IG_ICON} Your 3 Captions</div>', unsafe_allow_html=True)
        for i, cap in enumerate(caps, 1):
            safe_card(cap, "card card-ig", f"CAPTION {i}", "card-num card-num-accent")
            copy_box(cap, f"ig_cp_{i}", 130)
        st.markdown("")
        dl = "\n\n".join([f"CAPTION {i+1}:\n{c}" for i, c in enumerate(caps)])
        st.download_button(
            "⬇️ Download All Captions (.txt)", dl,
            file_name=f"instagram_{topic.strip().replace(' ','_')}.txt",
            mime="text/plain", use_container_width=True
        )
    else:
        empty_state("📸", "No captions yet", "Enter a topic in the sidebar, then click ⚡ Generate")

# ── YouTube ───────────────────────────────────────────────────
with tab_yt:
    st.markdown(
        f'<div style="display:flex;align-items:center;gap:8px;margin-bottom:.2rem">'
        f'{YT_ICON}<strong style="font-size:1.05rem;color:#fff">YouTube Title Generator</strong></div>',
        unsafe_allow_html=True
    )
    st.caption("Creates **3 high-CTR titles** proven to get clicks. Works for any niche.")
    st.markdown("")

    gen, regen = btns("yt")
    if gen or regen:
        if validate():
            if regen:
                st.session_state.regen_count += 1
            with st.spinner("🎬 Crafting titles..."):
                titles = generate_youtube_titles(topic.strip(), tone, length, niche, count=3)
                sc = engagement_score("youtube", tone, length)
                st.session_state.last_results.update({"youtube": titles, "yt_sc": sc})
                save_hist("YouTube", titles)

    if "youtube" in st.session_state.last_results:
        titles = st.session_state.last_results["youtube"]
        st.markdown("---")
        score_bar(st.session_state.last_results.get("yt_sc", 78))
        st.markdown(f'<div class="sec-lbl">{YT_ICON} Your 3 Titles</div>', unsafe_allow_html=True)
        for i, t in enumerate(titles, 1):
            safe_card(t, "card card-yt", f"TITLE #{i}", "card-num")
        copy_box("\n".join([f"{i+1}. {t}" for i, t in enumerate(titles)]), "yt_cp", 110)
        st.markdown("")
        st.download_button(
            "⬇️ Download Titles (.txt)", "\n".join(titles),
            file_name=f"youtube_{topic.strip().replace(' ','_')}.txt",
            mime="text/plain", use_container_width=True
        )
    else:
        empty_state("🎬", "No titles yet", "Enter a topic in the sidebar, then click ⚡ Generate")

# ── LinkedIn ──────────────────────────────────────────────────
with tab_li:
    st.markdown(
        f'<div style="display:flex;align-items:center;gap:8px;margin-bottom:.2rem">'
        f'{LI_ICON}<strong style="font-size:1.05rem;color:#fff">LinkedIn Post Generator</strong></div>',
        unsafe_allow_html=True
    )
    st.caption("Creates **2 professional posts** — human-written style, never robotic.")
    st.markdown("")

    gen, regen = btns("li")
    if gen or regen:
        if validate():
            if regen:
                st.session_state.regen_count += 1
            with st.spinner("💼 Writing posts..."):
                posts = generate_linkedin_posts(topic.strip(), tone, length, niche, count=2)
                sc = engagement_score("linkedin", tone, length)
                st.session_state.last_results.update({"linkedin": posts, "li_sc": sc})
                save_hist("LinkedIn", posts)

    if "linkedin" in st.session_state.last_results:
        posts = st.session_state.last_results["linkedin"]
        st.markdown("---")
        score_bar(st.session_state.last_results.get("li_sc", 75))
        st.markdown(f'<div class="sec-lbl">{LI_ICON} Your 2 Posts</div>', unsafe_allow_html=True)
        for i, post in enumerate(posts, 1):
            safe_card(post, "card card-li", f"POST {i}", "card-num card-num-accent")
            copy_box(post, f"li_cp_{i}", 200)
        combined = ("\n\n" + "—" * 40 + "\n\n").join(posts)
        st.markdown("")
        st.download_button(
            "⬇️ Download Posts (.txt)", combined,
            file_name=f"linkedin_{topic.strip().replace(' ','_')}.txt",
            mime="text/plain", use_container_width=True
        )
        st.info("💡 **Tip:** Copy the post, paste directly into LinkedIn. Click Regenerate for fresh variations!")
    else:
        empty_state("💼", "No posts yet", "Enter a topic in the sidebar, then click ⚡ Generate")

# ── Viral Hooks ───────────────────────────────────────────────
with tab_hook:
    st.markdown('<strong style="font-size:1.05rem;color:#fff">🔥 Viral Hook Generator</strong>', unsafe_allow_html=True)
    st.caption("Creates **5 attention-grabbing hooks** across psychology-based categories.")
    st.markdown("")

    gen, regen = btns("hook")
    if gen or regen:
        if validate():
            if regen:
                st.session_state.regen_count += 1
            with st.spinner("🔥 Generating viral hooks..."):
                hooks = generate_viral_hooks(topic.strip(), count=5)
                st.session_state.last_results["hooks"] = hooks
                save_hist("Viral Hooks", hooks)

    if "hooks" in st.session_state.last_results:
        hooks = st.session_state.last_results["hooks"]
        st.markdown("---")
        st.markdown('<div class="sec-lbl">🔥 Your 5 Viral Hooks</div>', unsafe_allow_html=True)
        all_txt = ""
        for h in hooks:
            col = "#22c55e" if h["score"] >= 85 else "#f59e0b" if h["score"] >= 75 else "#ef4444"
            safe_hook = html.escape(h["hook"])
            safe_cat = html.escape(h["category"])
            st.markdown(
                f'<div class="card card-hook">'
                f'<div class="card-hdr">'
                f'<span class="chip">{safe_cat}</span>'
                f'<span style="font-size:.75rem;font-weight:700;color:{col}">{h["score"]}/100 score</span>'
                f'</div>{safe_hook}</div>',
                unsafe_allow_html=True
            )
            all_txt += f'[{h["category"]}] Score:{h["score"]}/100\n{h["hook"]}\n\n'
        copy_box(all_txt.strip(), "hook_cp", 180)
        st.markdown("")
        st.download_button(
            "⬇️ Download Hooks (.txt)", all_txt,
            file_name=f"viral_hooks_{topic.strip().replace(' ','_')}.txt",
            mime="text/plain", use_container_width=True
        )
    else:
        empty_state("🔥", "No hooks yet", "Enter a topic in the sidebar, then click ⚡ Generate")

# ── Generate All ──────────────────────────────────────────────
with tab_all:
    st.markdown('<strong style="font-size:1.05rem;color:#fff">⚡ Generate Everything at Once</strong>', unsafe_allow_html=True)
    st.caption("One click → **3 Instagram captions + 3 YouTube titles + 2 LinkedIn posts** all at once!")
    st.markdown("")

    c1, c2, c3 = st.columns([3, 2, 3])
    with c1:
        ga = st.button("⚡ Generate All Now", key="gen_all", use_container_width=True)
    with c2:
        ra = st.button("♻️ Regenerate", key="regen_all", use_container_width=True,
                       disabled=not all(k in st.session_state.last_results for k in ["instagram", "youtube", "linkedin"]))

    if ga or ra:
        if validate():
            if ra:
                st.session_state.regen_count += 1
            with st.spinner("⚡ Generating all content — takes a moment..."):
                res = generate_all(topic.strip(), tone, length, niche)
                st.session_state.last_results.update(res)
                save_hist("All", res)
            st.success("✅ All content generated! Scroll down to see results.")

    if all(k in st.session_state.last_results for k in ["instagram", "youtube", "linkedin"]):
        st.markdown("---")

        st.markdown(f'<div class="sec-lbl">{IG_ICON} Instagram Captions</div>', unsafe_allow_html=True)
        for i, c in enumerate(st.session_state.last_results["instagram"], 1):
            safe_card(c, "card card-ig", f"CAPTION {i}", "card-num card-num-accent")

        st.markdown(f'<div class="sec-lbl" style="margin-top:1rem">{YT_ICON} YouTube Titles</div>', unsafe_allow_html=True)
        for i, t in enumerate(st.session_state.last_results["youtube"], 1):
            safe_card(t, "card card-yt", f"TITLE #{i}", "card-num")

        st.markdown(f'<div class="sec-lbl" style="margin-top:1rem">{LI_ICON} LinkedIn Posts</div>', unsafe_allow_html=True)
        for i, p in enumerate(st.session_state.last_results["linkedin"], 1):
            safe_card(p, "card card-li", f"POST {i}", "card-num card-num-accent")

        all_text = format_output_for_file(topic, tone, length, niche, st.session_state.last_results)
        st.markdown("---")
        st.download_button(
            "⬇️ Download Everything (.txt)", all_text,
            file_name=f"all_content_{topic.strip().replace(' ','_')}.txt",
            mime="text/plain", use_container_width=True
        )
    else:
        empty_state(
            "⚡",
            "Generate everything in one click",
            "Enter your topic in the sidebar, then click ⚡ Generate All Now"
        )

st.markdown(
    '<div class="footer">AI Content Generator Pro · Built by Leon Knight · No paid APIs · Free forever 🚀</div>',
    unsafe_allow_html=True
)
