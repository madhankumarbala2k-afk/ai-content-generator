# ============================================================
#   AI CONTENT GENERATOR PRO — Streamlit Web App (app.py)
#   Run with: python -m streamlit run app.py
# ============================================================

import streamlit as st
import datetime
# Import all generator functions from our core engine
from generator import (
    generate_instagram_captions,
    generate_youtube_titles,
    generate_linkedin_posts,
    generate_all,
    format_output_for_file,
)

# ──────────────────────────────────────────────────────────────
# PAGE CONFIG — must be the very first Streamlit call
# ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Content Generator Pro",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ──────────────────────────────────────────────────────────────
# CUSTOM CSS — Dark premium UI
# ──────────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

    .stApp {
        background: linear-gradient(135deg, #0a0a1a 0%, #1a1040 50%, #0d1f3c 100%);
    }

    /* ── Header ── */
    .hero-title {
        text-align: center;
        font-size: 3rem;
        font-weight: 800;
        background: linear-gradient(90deg, #a78bfa, #60a5fa, #34d399);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.2rem;
        letter-spacing: -0.5px;
    }
    .hero-sub {
        text-align: center;
        color: #64748b;
        font-size: 1rem;
        margin-bottom: 0.5rem;
    }

    /* ── Sidebar labels ── */
    .sidebar-label {
        color: #a78bfa;
        font-weight: 600;
        font-size: 0.78rem;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        margin-bottom: 0.2rem;
    }

    /* ── Output cards ── */
    .output-card {
        background: rgba(255,255,255,0.04);
        border: 1px solid rgba(167,139,250,0.25);
        border-radius: 14px;
        padding: 1.4rem 1.6rem;
        margin-bottom: 1rem;
        color: #e2e8f0;
        line-height: 1.9;
        white-space: pre-line;
        font-size: 0.96rem;
    }
    .output-card-linkedin {
        background: rgba(255,255,255,0.04);
        border: 1px solid rgba(52,211,153,0.3);
        border-left: 4px solid #34d399;
        border-radius: 14px;
        padding: 1.4rem 1.6rem;
        margin-bottom: 1rem;
        color: #e2e8f0;
        line-height: 2;
        white-space: pre-line;
        font-size: 0.96rem;
    }
    .output-card-yt {
        background: rgba(255,255,255,0.04);
        border-left: 4px solid #f472b6;
        border-radius: 8px;
        padding: 0.9rem 1.2rem;
        margin-bottom: 0.7rem;
        color: #e2e8f0;
        font-size: 0.97rem;
    }

    /* ── Section label ── */
    .section-label {
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.1em;
        text-transform: uppercase;
        color: #a78bfa;
        margin-bottom: 0.6rem;
    }

    /* ── History box ── */
    .history-box {
        background: rgba(255,255,255,0.03);
        border: 1px solid rgba(255,255,255,0.07);
        border-radius: 10px;
        padding: 0.9rem 1.2rem;
        color: #94a3b8;
        font-size: 0.88rem;
        margin-bottom: 0.5rem;
        white-space: pre-line;
    }

    /* ── Footer ── */
    .footer {
        text-align: center;
        color: #334155;
        font-size: 0.78rem;
        margin-top: 3rem;
        border-top: 1px solid rgba(255,255,255,0.05);
        padding-top: 1rem;
    }

    /* ── Streamlit component overrides ── */
    div[data-testid="stTabs"] button { color: #94a3b8 !important; }
    div[data-testid="stTabs"] button[aria-selected="true"] {
        color: #a78bfa !important;
        border-bottom-color: #a78bfa !important;
    }
</style>
""", unsafe_allow_html=True)


# ──────────────────────────────────────────────────────────────
# SESSION STATE — persists data between button clicks
# ──────────────────────────────────────────────────────────────
# Initialize session state keys if they don't exist yet
if "history" not in st.session_state:
    st.session_state.history = []       # List of past generation summaries

if "last_results" not in st.session_state:
    st.session_state.last_results = {}  # Most recent generated content

if "regen_count" not in st.session_state:
    st.session_state.regen_count = 0    # Tracks how many times user regenerated


# ──────────────────────────────────────────────────────────────
# SIDEBAR — All settings live here
# ──────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ⚙️ Settings")
    st.markdown("---")

    st.markdown('<div class="sidebar-label">🎭 Tone</div>', unsafe_allow_html=True)
    tone = st.selectbox(
        label="tone",
        options=["Professional", "Casual", "Funny", "Motivational", "Storytelling"],
        label_visibility="collapsed",
        help="Changes the style and voice of all generated content",
    )

    st.markdown('<div class="sidebar-label">📏 Output Length</div>', unsafe_allow_html=True)
    length = st.selectbox(
        label="length",
        options=["Short", "Medium", "Long"],
        index=1,
        label_visibility="collapsed",
        help="Short = punchy, Medium = balanced, Long = detailed",
    )

    st.markdown('<div class="sidebar-label">🏷️ Niche</div>', unsafe_allow_html=True)
    niche = st.selectbox(
        label="niche",
        options=["Fitness", "Business", "Technology", "Education", "Motivation"],
        label_visibility="collapsed",
        help="Adds niche-specific vocabulary and hashtags",
    )

    st.markdown("---")

    # Topic input in sidebar so it's always visible
    st.markdown('<div class="sidebar-label">💬 Your Topic</div>', unsafe_allow_html=True)
    topic = st.text_input(
        label="topic",
        placeholder="e.g. learning coding, leadership, AI...",
        label_visibility="collapsed",
    )

    st.markdown("---")

    # Display regeneration count
    if st.session_state.regen_count > 0:
        st.caption(f"🔄 Regenerated {st.session_state.regen_count} time(s) this session")

    # Clear history button
    if st.button("🗑️ Clear History", use_container_width=True):
        st.session_state.history = []
        st.session_state.last_results = {}
        st.session_state.regen_count = 0
        st.success("History cleared!")


# ──────────────────────────────────────────────────────────────
# HERO HEADER
# ──────────────────────────────────────────────────────────────
st.markdown('<div class="hero-title">🚀 AI Content Generator Pro</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="hero-sub">Generate Instagram · YouTube · LinkedIn content — '
    'no API needed · free forever</div>',
    unsafe_allow_html=True,
)
st.markdown("---")


# ──────────────────────────────────────────────────────────────
# HELPER — Render generate/regenerate buttons side by side
# ──────────────────────────────────────────────────────────────
def render_buttons(tab_key):
    """Returns (generate_clicked, regenerate_clicked) for a given tab."""
    c1, c2, c3 = st.columns([2, 2, 3])
    with c1:
        gen = st.button("⚡ Generate", key=f"gen_{tab_key}", use_container_width=True)
    with c2:
        regen = st.button("🔄 Regenerate", key=f"regen_{tab_key}", use_container_width=True)
    return gen, regen


# ──────────────────────────────────────────────────────────────
# HELPER — Validate topic input
# ──────────────────────────────────────────────────────────────
def validate_topic():
    """Show warning and return False if topic is empty."""
    if not topic.strip():
        st.warning("⚠️ Please enter a topic in the sidebar before generating!")
        return False
    return True


# ──────────────────────────────────────────────────────────────
# HELPER — Save to session history
# ──────────────────────────────────────────────────────────────
def save_to_history(content_type, topic, tone, results):
    """Append a history entry with timestamp."""
    entry = {
        "time":  datetime.datetime.now().strftime("%H:%M:%S"),
        "type":  content_type,
        "topic": topic.title(),
        "tone":  tone,
        "data":  results,
    }
    st.session_state.history.insert(0, entry)  # newest first
    if len(st.session_state.history) > 10:
        st.session_state.history = st.session_state.history[:10]  # keep last 10


# ──────────────────────────────────────────────────────────────
# TABS — Instagram / YouTube / LinkedIn / Multi Generate
# ──────────────────────────────────────────────────────────────
tab_insta, tab_yt, tab_li, tab_multi = st.tabs([
    "📸  Instagram", "🎬  YouTube", "💼  LinkedIn", "⚡  Multi Generate"
])


# ── TAB 1: INSTAGRAM ──────────────────────────────────────────
with tab_insta:
    st.subheader("📸 Instagram Caption Generator")
    st.caption("Generates 3 unique captions — click Regenerate for fresh variations.")

    gen, regen = render_buttons("insta")

    if gen or regen:
        if validate_topic():
            if regen:
                st.session_state.regen_count += 1

            with st.spinner("✨ Writing your captions..."):
                captions = generate_instagram_captions(
                    topic.strip(), tone, length, niche, count=3
                )
                st.session_state.last_results["instagram"] = captions
                save_to_history("Instagram", topic, tone, captions)

    # Display results if we have them
    if "instagram" in st.session_state.last_results:
        captions = st.session_state.last_results["instagram"]
        st.markdown("---")
        st.markdown('<div class="section-label">📸 Your Instagram Captions</div>', unsafe_allow_html=True)

        for i, cap in enumerate(captions, 1):
            st.markdown(f'<div class="output-card"><strong>Caption {i}</strong><br><br>{cap}</div>', unsafe_allow_html=True)
            # Text area for easy copying
            st.text_area(
                label=f"Copy Caption {i}",
                value=cap,
                height=130,
                key=f"insta_copy_{i}",
                label_visibility="collapsed",
            )

        # Download button
        file_content = "\n\n".join(
            [f"CAPTION {i+1}:\n{c}" for i, c in enumerate(captions)]
        )
        st.download_button(
            label="⬇️ Download Captions (.txt)",
            data=file_content,
            file_name=f"instagram_captions_{topic.replace(' ','_')}.txt",
            mime="text/plain",
            use_container_width=True,
        )
        st.success("✅ Generated! Click 'Regenerate' for fresh ideas anytime.")


# ── TAB 2: YOUTUBE ──────────────────────────────────────────
with tab_yt:
    st.subheader("🎬 YouTube Title Generator")
    st.caption("Generates 3 unique title ideas — proven formulas for each tone.")

    gen, regen = render_buttons("yt")

    if gen or regen:
        if validate_topic():
            if regen:
                st.session_state.regen_count += 1

            with st.spinner("🎬 Crafting your titles..."):
                titles = generate_youtube_titles(
                    topic.strip(), tone, length, niche, count=3
                )
                st.session_state.last_results["youtube"] = titles
                save_to_history("YouTube", topic, tone, titles)

    if "youtube" in st.session_state.last_results:
        titles = st.session_state.last_results["youtube"]
        st.markdown("---")
        st.markdown('<div class="section-label">🎬 Your YouTube Title Ideas</div>', unsafe_allow_html=True)

        for i, title in enumerate(titles, 1):
            st.markdown(
                f'<div class="output-card-yt"><strong>#{i}</strong> &nbsp; {title}</div>',
                unsafe_allow_html=True,
            )

        # All titles in one copyable box
        combined = "\n".join([f"{i+1}. {t}" for i, t in enumerate(titles)])
        st.text_area(
            label="Copy All Titles",
            value=combined,
            height=110,
            key="yt_copy_all",
            label_visibility="collapsed",
        )

        st.download_button(
            label="⬇️ Download Titles (.txt)",
            data=combined,
            file_name=f"youtube_titles_{topic.replace(' ','_')}.txt",
            mime="text/plain",
            use_container_width=True,
        )
        st.success("✅ Generated! Click 'Regenerate' for a fresh set.")


# ── TAB 3: LINKEDIN ──────────────────────────────────────────
with tab_li:
    st.subheader("💼 LinkedIn Post Generator")
    st.caption("Generates 2 human-written posts — professional, natural, not robotic.")

    gen, regen = render_buttons("li")

    if gen or regen:
        if validate_topic():
            if regen:
                st.session_state.regen_count += 1

            with st.spinner("💼 Writing your LinkedIn posts..."):
                posts = generate_linkedin_posts(
                    topic.strip(), tone, length, niche, count=2
                )
                st.session_state.last_results["linkedin"] = posts
                save_to_history("LinkedIn", topic, tone, posts)

    if "linkedin" in st.session_state.last_results:
        posts = st.session_state.last_results["linkedin"]
        st.markdown("---")
        st.markdown('<div class="section-label">💼 Your LinkedIn Posts</div>', unsafe_allow_html=True)

        for i, post in enumerate(posts, 1):
            st.markdown(
                f'<div class="output-card-linkedin"><strong>Post {i}</strong><br><br>{post}</div>',
                unsafe_allow_html=True,
            )
            st.text_area(
                label=f"Copy Post {i}",
                value=post,
                height=200,
                key=f"li_copy_{i}",
                label_visibility="collapsed",
            )

        combined = "\n\n" + ("—" * 40 + "\n\n").join(posts)
        st.download_button(
            label="⬇️ Download Posts (.txt)",
            data=combined,
            file_name=f"linkedin_posts_{topic.replace(' ','_')}.txt",
            mime="text/plain",
            use_container_width=True,
        )
        st.info("💡 Tip: Paste directly into LinkedIn. Click 'Regenerate' for fresh ideas!")
        st.success("✅ Generated!")


# ── TAB 4: MULTI GENERATE ────────────────────────────────────
with tab_multi:
    st.subheader("⚡ Multi Content Generator")
    st.caption("Generate all platforms at once: 3 captions + 3 titles + 2 LinkedIn posts.")

    c1, c2 = st.columns([3, 1])
    with c1:
        gen_all = st.button("⚡ Generate Everything", key="gen_multi", use_container_width=True)
    with c2:
        regen_all = st.button("🔄 Regenerate", key="regen_multi", use_container_width=True)

    if gen_all or regen_all:
        if validate_topic():
            if regen_all:
                st.session_state.regen_count += 1

            with st.spinner("🚀 Generating all content..."):
                all_results = generate_all(topic.strip(), tone, length, niche)
                st.session_state.last_results.update(all_results)
                save_to_history("Multi", topic, tone, all_results)

    if all(k in st.session_state.last_results for k in ["instagram", "youtube", "linkedin"]):
        st.markdown("---")

        # ── Instagram Section ──
        st.markdown('<div class="section-label">📸 Instagram Captions</div>', unsafe_allow_html=True)
        for i, cap in enumerate(st.session_state.last_results["instagram"], 1):
            st.markdown(f'<div class="output-card"><strong>Caption {i}</strong><br><br>{cap}</div>', unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # ── YouTube Section ──
        st.markdown('<div class="section-label">🎬 YouTube Titles</div>', unsafe_allow_html=True)
        for i, title in enumerate(st.session_state.last_results["youtube"], 1):
            st.markdown(f'<div class="output-card-yt"><strong>#{i}</strong> &nbsp; {title}</div>', unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # ── LinkedIn Section ──
        st.markdown('<div class="section-label">💼 LinkedIn Posts</div>', unsafe_allow_html=True)
        for i, post in enumerate(st.session_state.last_results["linkedin"], 1):
            st.markdown(f'<div class="output-card-linkedin"><strong>Post {i}</strong><br><br>{post}</div>', unsafe_allow_html=True)

        # ── Download All ──
        all_text = format_output_for_file(
            topic, tone, length, niche, st.session_state.last_results
        )
        st.markdown("---")
        st.download_button(
            label="⬇️ Download All Content (.txt)",
            data=all_text,
            file_name=f"all_content_{topic.replace(' ','_')}.txt",
            mime="text/plain",
            use_container_width=True,
        )
        st.success("✅ All content generated! Download or copy from the boxes above.")


# ──────────────────────────────────────────────────────────────
# SESSION HISTORY — at the bottom of the page
# ──────────────────────────────────────────────────────────────
if st.session_state.history:
    st.markdown("---")
    with st.expander("🕒 Session History (last 10 generations)", expanded=False):
        for entry in st.session_state.history:
            label = f"[{entry['time']}] {entry['type']} — \"{entry['topic']}\" ({entry['tone']})"
            st.markdown(f'<div class="history-box">{label}</div>', unsafe_allow_html=True)


# ──────────────────────────────────────────────────────────────
# FOOTER
# ──────────────────────────────────────────────────────────────
st.markdown(
    '<div class="footer">AI Content Generator Pro · Built with Python & Streamlit · '
    'No paid APIs · Free forever 🚀</div>',
    unsafe_allow_html=True,
)
