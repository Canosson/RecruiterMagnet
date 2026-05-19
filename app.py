from dotenv import load_dotenv

load_dotenv()

import html as _html
import streamlit as st
import streamlit.components.v1 as components
from state import AgentState
from graph import graph
from db import init_db, save_run, load_history

st.set_page_config(
    page_icon="👩🏻‍💼",
    page_title="Recruiter Magnet",
    layout="centered",
)

init_db()

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700&display=swap');

/* ── Base ─────────────────────────────────────────────────────── */
*, *::before, *::after { box-sizing: border-box; }

[data-testid="stAppViewContainer"],
[data-testid="stHeader"],
[data-testid="stToolbar"] {
    background-color: #f9fafb;
}
.block-container {
    padding-top: 3rem;
    max-width: 740px;
}
.stMarkdown p, .stTextArea label, .stCaption p,
[data-testid="stWidgetLabel"] p {
    font-family: 'Outfit', -apple-system, sans-serif !important;
}

/* ── Brand header ─────────────────────────────────────────────── */
.brand-wrap {
    display: flex;
    align-items: center;
    gap: 14px;
    margin-bottom: 10px;
}
.brand-accent {
    width: 4px;
    height: 38px;
    background: #0A66C2;
    border-radius: 2px;
    flex-shrink: 0;
}
.brand-name {
    font-family: 'Outfit', sans-serif;
    font-size: 1.65rem;
    font-weight: 700;
    color: #0f172a;
    letter-spacing: -0.025em;
    line-height: 1;
}
.brand-sub {
    font-family: 'Outfit', sans-serif;
    font-size: 0.88rem;
    color: #64748b;
    line-height: 1.55;
    max-width: 540px;
    margin: 0 0 1.5rem 18px;
}

/* ── Primary button ───────────────────────────────────────────── */
button[data-testid="stBaseButton-primary"] {
    background-color: #0A66C2 !important;
    border: none !important;
    border-radius: 6px !important;
    padding: 0.58rem 1.75rem !important;
    font-family: 'Outfit', sans-serif !important;
    font-size: 0.88rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.015em !important;
    box-shadow: 0 1px 3px rgba(10, 102, 194, 0.18),
                0 1px 2px rgba(10, 102, 194, 0.1);
    transition: background-color 200ms cubic-bezier(0.16, 1, 0.3, 1),
                transform           130ms cubic-bezier(0.16, 1, 0.3, 1),
                box-shadow          200ms cubic-bezier(0.16, 1, 0.3, 1) !important;
}
@media (hover: hover) and (pointer: fine) {
    button[data-testid="stBaseButton-primary"]:hover {
        background-color: #004182 !important;
        box-shadow: 0 4px 14px rgba(10, 102, 194, 0.28) !important;
    }
}
button[data-testid="stBaseButton-primary"]:active {
    transform: scale(0.98) translateY(1px) !important;
    box-shadow: 0 1px 2px rgba(10, 102, 194, 0.1) !important;
}

/* ── Text area & text input ───────────────────────────────────── */
textarea, input[type="text"] {
    background-color: #ffffff !important;
    border: 1.5px solid #e2e8f0 !important;
    border-radius: 8px !important;
    font-family: 'Outfit', sans-serif !important;
    font-size: 0.93rem !important;
    color: #0f172a !important;
    transition: border-color 200ms cubic-bezier(0.16, 1, 0.3, 1),
                box-shadow   200ms cubic-bezier(0.16, 1, 0.3, 1) !important;
}
textarea:focus, input[type="text"]:focus {
    border-color: #0A66C2 !important;
    box-shadow: 0 0 0 3px rgba(10, 102, 194, 0.1) !important;
    outline: none !important;
}
textarea::placeholder, input[type="text"]::placeholder { color: #94a3b8 !important; }

/* ── Score layout: large Overall + 2x2 sub-grid ──────────────── */
.score-layout {
    display: grid;
    grid-template-columns: 148px 1fr;
    gap: 10px;
    margin: 0.6rem 0 1.4rem;
}
.score-overall {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 22px 12px;
    box-shadow: 0 2px 10px rgba(15, 23, 42, 0.06),
                0 1px 3px  rgba(15, 23, 42, 0.04);
}
.score-overall-num {
    font-family: 'Outfit', sans-serif;
    font-size: 3rem;
    font-weight: 700;
    line-height: 1;
    font-variant-numeric: tabular-nums;
}
.score-overall-denom {
    font-family: 'Outfit', sans-serif;
    font-size: 0.8rem;
    color: #94a3b8;
    margin-top: 2px;
}
.score-overall-label {
    font-family: 'Outfit', sans-serif;
    font-size: 0.62rem;
    font-weight: 600;
    color: #94a3b8;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    margin-top: 8px;
}
.score-sub-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px;
}
.score-sub {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 10px;
    padding: 13px 15px;
    display: flex;
    flex-direction: column;
    gap: 4px;
    box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
    transition: box-shadow 200ms cubic-bezier(0.16, 1, 0.3, 1),
                transform  200ms cubic-bezier(0.16, 1, 0.3, 1);
}
@media (hover: hover) and (pointer: fine) {
    .score-sub:hover {
        box-shadow: 0 4px 14px rgba(15, 23, 42, 0.08);
        transform: translateY(-1px);
    }
}
.score-sub-num {
    font-family: 'Outfit', sans-serif;
    font-size: 1.45rem;
    font-weight: 700;
    line-height: 1;
    font-variant-numeric: tabular-nums;
}
.score-sub-label {
    font-family: 'Outfit', sans-serif;
    font-size: 0.65rem;
    font-weight: 500;
    color: #94a3b8;
    text-transform: uppercase;
    letter-spacing: 0.07em;
}

/* ── Section & feature labels ─────────────────────────────────── */
.section-label {
    font-family: 'Outfit', sans-serif;
    font-size: 0.67rem;
    font-weight: 600;
    color: #94a3b8;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    margin: 0 0 0.65rem;
}
.feature-label {
    font-family: 'Outfit', sans-serif;
    font-size: 0.67rem;
    font-weight: 600;
    color: #94a3b8;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    margin: 0 0 0.5rem;
}

/* ── Post code block ──────────────────────────────────────────── */
[data-testid="stCode"],
[data-testid="stCode"] > div,
[data-testid="stCode"] > div > div {
    max-width: 100% !important;
    overflow-x: hidden !important;
}
[data-testid="stCode"] pre {
    background-color: #ffffff !important;
    border: 1px solid #e2e8f0 !important;
    border-radius: 10px !important;
    padding: 22px 24px !important;
    font-family: 'Outfit', -apple-system, BlinkMacSystemFont, sans-serif !important;
    font-size: 0.93rem !important;
    line-height: 1.74 !important;
    color: #0f172a !important;
    white-space: pre-wrap !important;
    word-break: break-word !important;
    overflow-wrap: anywhere !important;
    max-width: 100% !important;
    overflow-x: hidden !important;
    overflow-y: auto !important;
    box-shadow: 0 1px 4px rgba(15, 23, 42, 0.05) !important;
}

/* ── Expander ─────────────────────────────────────────────────── */
[data-testid="stExpander"] {
    background: #ffffff !important;
    border-radius: 10px !important;
    border: 1px solid #e2e8f0 !important;
    box-shadow: 0 1px 4px rgba(15, 23, 42, 0.04) !important;
}
[data-testid="stExpander"] p {
    font-family: 'Outfit', sans-serif !important;
    font-size: 0.9rem !important;
    line-height: 1.65 !important;
    color: #334155 !important;
}

/* ── Caption ──────────────────────────────────────────────────── */
[data-testid="stCaptionContainer"] p {
    font-family: 'Outfit', sans-serif !important;
    color: #94a3b8 !important;
    font-size: 0.78rem !important;
}

/* ── Draft prose card ────────────────────────────────────────── */
.draft-card {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 10px;
    padding: 44px 24px 22px;
    position: relative;
    font-family: 'Outfit', -apple-system, BlinkMacSystemFont, sans-serif;
    font-size: 0.9rem;
    line-height: 1.65;
    color: #334155;
    box-shadow: 0 1px 4px rgba(15, 23, 42, 0.05);
    word-break: break-word;
    overflow-wrap: break-word;
    white-space: pre-wrap;
}

/* ── Empty state ──────────────────────────────────────────────── */
.empty-state {
    border: 1.5px dashed #cbd5e1;
    border-radius: 12px;
    padding: 36px 28px;
    text-align: center;
    margin: 0.5rem 0 1rem;
}
.empty-state-title {
    font-family: 'Outfit', sans-serif;
    font-size: 0.88rem;
    font-weight: 500;
    color: #94a3b8;
    margin: 0;
}
.empty-state-hint {
    font-family: 'Outfit', sans-serif;
    font-size: 0.78rem;
    color: #cbd5e1;
    margin: 6px 0 0;
}

/* ── History panel ────────────────────────────────────────────── */
.history-row {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 10px;
    padding: 14px 18px;
    margin-bottom: 8px;
    display: flex;
    align-items: center;
    gap: 16px;
    box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
}
.history-score {
    font-family: 'Outfit', sans-serif;
    font-size: 1.55rem;
    font-weight: 700;
    line-height: 1;
    font-variant-numeric: tabular-nums;
    flex-shrink: 0;
    width: 28px;
    text-align: center;
}
.history-meta {
    flex: 1;
    min-width: 0;
}
.history-topic {
    font-family: 'Outfit', sans-serif;
    font-size: 0.88rem;
    font-weight: 500;
    color: #0f172a;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}
.history-detail {
    font-family: 'Outfit', sans-serif;
    font-size: 0.72rem;
    color: #94a3b8;
    margin-top: 3px;
}
.history-empty {
    font-family: 'Outfit', sans-serif;
    font-size: 0.82rem;
    color: #94a3b8;
    text-align: center;
    padding: 20px 0;
}

/* ── Divider ──────────────────────────────────────────────────── */
hr {
    border-color: #e2e8f0 !important;
    margin: 1.75rem 0 !important;
}

/* ── Reduced motion ───────────────────────────────────────────── */
@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        transition-duration: 0ms !important;
        animation-duration: 0ms !important;
    }
}
</style>
"""


def _score_color(score: int) -> str:
    if score >= 8:
        return "#059669"   # emerald
    if score >= 6:
        return "#d97706"   # amber
    return "#64748b"       # slate — no red per design constraint


def _render_scores(critique) -> str:
    overall_color = _score_color(critique.overall_score)
    subs = [
        ("Hook",         critique.hook_score),
        ("Relevance",    critique.relevance_score),
        ("Authenticity", critique.authenticity_score),
        ("CTA",          critique.cta_score),
    ]
    sub_cards = "".join(
        f'<div class="score-sub">'
        f'<span class="score-sub-num" style="color:{_score_color(v)}">{v}</span>'
        f'<span class="score-sub-label">{label}</span>'
        f'</div>'
        for label, v in subs
    )
    return (
        f'<div class="score-layout">'
        f'  <div class="score-overall">'
        f'    <span class="score-overall-num" style="color:{overall_color}">{critique.overall_score}</span>'
        f'    <span class="score-overall-denom">/ 10</span>'
        f'    <span class="score-overall-label">Overall</span>'
        f'  </div>'
        f'  <div class="score-sub-grid">{sub_cards}</div>'
        f'</div>'
    )


# ── Page ────────────────────────────────────────────────────────────────────────
st.markdown(CSS, unsafe_allow_html=True)

st.markdown(
    '<div class="brand-wrap">'
    '  <div class="brand-accent"></div>'
    '  <span class="brand-name">Recruiter Magnet 👩🏻‍💼</span>'
    '</div>'
    '<p class="brand-sub">Describe a topic or experience. The agent will search the web, draft a post, '
    'critique it against five dimensions, and provide a revised version for you to post on LinkedIn.</p>',
    unsafe_allow_html=True,
)

st.divider()

# ── Topic input ──────────────────────────────────────────────────────────────────
topic = st.text_area(
    "What do you want to post about?",
    placeholder=(
        "e.g. I am a Digital Product Owner who wants to leverage on recently acquired knowledge "
        "on GenAI and Agentic AI to catch recruiters attention and grow my career."
    ),
    height=130,
)

# ── Optional: Voice Calibration ──────────────────────────────────────────────────
with st.expander("Calibrate to your voice  (optional)"):
    st.markdown('<p class="feature-label">Your existing LinkedIn posts</p>', unsafe_allow_html=True)
    voice_samples = st.text_area(
        "voice_samples",
        placeholder=(
            "Paste 2–3 of your existing LinkedIn posts here, separated by a blank line. "
            "The agent will match your sentence length, tone, and vocabulary exactly."
        ),
        height=180,
        label_visibility="collapsed",
    )

# ── Optional: Persona Targeting ──────────────────────────────────────────────────
with st.expander("Target a recruiter persona  (optional)"):
    st.markdown('<p class="feature-label">Who should this post attract?</p>', unsafe_allow_html=True)
    target_persona = st.text_input(
        "target_persona",
        placeholder='e.g. "ML Engineer at a Series B startup" or "Product Manager at a Fortune 500"',
        label_visibility="collapsed",
    )

# ── Generate button ───────────────────────────────────────────────────────────────
run = st.button("Generate post", type="primary")

# Per-keystroke disabled sync — Streamlit only reruns on blur, so we watch
# the textarea's input event directly and toggle the button in the DOM.
components.html("""
<script>
(function poll() {
    var doc = window.parent.document;
    var ta  = doc.querySelector('textarea');
    var btn = doc.querySelector('button[data-testid="stBaseButton-primary"]');
    if (!ta || !btn) { setTimeout(poll, 100); return; }
    function sync() { btn.disabled = ta.value.trim().length === 0; }
    ta.addEventListener('input', sync);
    sync();
})();
</script>
""", height=0, scrolling=False)

if "result" not in st.session_state:
    st.session_state.result = None

if run and topic.strip():
    st.session_state.result = None

    initial_state: AgentState = {
        "topic": topic.strip(),
        "draft": "",
        "critique": None,
        "iterations": 0,
        "search_results": None,
        "final_post": None,
        "voice_samples": voice_samples.strip() or None,
        "target_persona": target_persona.strip() or None,
    }
    accumulated: dict = dict(initial_state)

    with st.status("Running agent…", expanded=True) as status:
        for event in graph.stream(initial_state, stream_mode="updates"):
            for node_name, update in event.items():
                accumulated.update(update)
                if node_name == "generate_post":
                    st.markdown("Search complete — initial draft generated")
                elif node_name == "critique_post":
                    c = accumulated.get("critique")
                    if c:
                        st.markdown(f"Critique complete — overall score: **{c.overall_score} / 10**")
                elif node_name == "revise_post":
                    st.markdown(f"Revision {accumulated.get('iterations', 0)} complete")
        status.update(label="Post ready", state="complete", expanded=False)

    st.session_state.result = accumulated

    # Persist to history
    c = accumulated.get("critique")
    if c:
        save_run(
            topic=topic.strip(),
            persona=target_persona.strip() or None,
            draft=accumulated.get("draft", ""),
            hook_score=c.hook_score,
            relevance_score=c.relevance_score,
            authenticity_score=c.authenticity_score,
            cta_score=c.cta_score,
            overall_score=c.overall_score,
            iterations=accumulated.get("iterations", 0),
        )

# ── Results ─────────────────────────────────────────────────────────────────────
if st.session_state.result:
    res        = st.session_state.result
    critique   = res.get("critique")
    draft      = res.get("draft", "")
    iterations = res.get("iterations", 0)

    st.divider()
    st.markdown('<p class="section-label">Quality scores</p>', unsafe_allow_html=True)

    if critique:
        st.markdown(_render_scores(critique), unsafe_allow_html=True)
        st.caption(f"Completed in {iterations} revision(s)")

    st.divider()
    st.markdown('<p class="section-label">Your LinkedIn post</p>', unsafe_allow_html=True)

    st.markdown(
        f'<div class="draft-card">{_html.escape(draft)}</div>',
        unsafe_allow_html=True,
    )
    components.html("""
<script>
(function poll() {
    var doc = window.parent.document;
    var card = doc.querySelector('.draft-card');
    if (!card) { setTimeout(poll, 100); return; }
    if (card.querySelector('.copy-btn')) return;

    var text = card.innerText.trim();

    var btn = doc.createElement('button');
    btn.className = 'copy-btn';
    btn.textContent = 'Copy';
    Object.assign(btn.style, {
        position:     'absolute',
        top:          '11px',
        right:        '14px',
        padding:      '4px 13px',
        fontFamily:   'Outfit,-apple-system,sans-serif',
        fontSize:     '0.72rem',
        fontWeight:   '600',
        color:        '#0A66C2',
        background:   '#f0f7ff',
        border:       '1px solid #bfdbfe',
        borderRadius: '6px',
        cursor:       'pointer',
        letterSpacing:'0.02em',
        transition:   'background 150ms,color 150ms,border-color 150ms',
        lineHeight:   '1.6',
    });

    btn.addEventListener('mouseenter', function () {
        if (btn.textContent !== 'Copied!') btn.style.background = '#dbeafe';
    });
    btn.addEventListener('mouseleave', function () {
        if (btn.textContent !== 'Copied!') btn.style.background = '#f0f7ff';
    });
    btn.addEventListener('click', function () {
        navigator.clipboard.writeText(text).then(function () {
            btn.textContent   = 'Copied!';
            btn.style.color   = '#059669';
            btn.style.background    = '#dcfce7';
            btn.style.borderColor   = '#bbf7d0';
            setTimeout(function () {
                btn.textContent   = 'Copy';
                btn.style.color   = '#0A66C2';
                btn.style.background  = '#f0f7ff';
                btn.style.borderColor = '#bfdbfe';
            }, 2000);
        });
    });

    card.appendChild(btn);
})();
</script>
""", height=0, scrolling=False)

    if critique:
        with st.expander("View critique feedback"):
            st.markdown(critique.feedback)

else:
    st.markdown(
        '<div class="empty-state">'
        '<p class="empty-state-title">Your post and quality scores will appear here</p>'
        '<p class="empty-state-hint">Enter a topic above and click Generate post to begin</p>'
        '</div>',
        unsafe_allow_html=True,
    )

# ── Post History ─────────────────────────────────────────────────────────────────
st.divider()
st.markdown('<p class="section-label">Post history</p>', unsafe_allow_html=True)

rows = load_history(limit=20)
if not rows:
    st.markdown(
        '<p class="history-empty">No runs yet — your history will appear here after generating a post.</p>',
        unsafe_allow_html=True,
    )
else:
    for row in rows:
        score_color  = _score_color(row["overall_score"])
        persona_part = f" &middot; {row['persona']}" if row["persona"] else ""
        date_str     = row["created_at"][:10]
        sub_scores   = (
            f"Hook {row['hook_score']} &middot; "
            f"Rel {row['relevance_score']} &middot; "
            f"Auth {row['authenticity_score']} &middot; "
            f"CTA {row['cta_score']}"
        )
        st.markdown(
            f'<div class="history-row">'
            f'  <span class="history-score" style="color:{score_color}">{row["overall_score"]}</span>'
            f'  <div class="history-meta">'
            f'    <div class="history-topic">{row["topic"][:80]}</div>'
            f'    <div class="history-detail">'
            f'      {date_str}{persona_part} &middot; {row["iterations"]} revision(s)'
            f'      &middot; {sub_scores}'
            f'    </div>'
            f'  </div>'
            f'</div>',
            unsafe_allow_html=True,
        )
        with st.expander("View post"):
            st.code(row["draft"], language=None)
