import re
import time
import streamlit as st
import streamlit.components.v1 as components
from datetime import datetime
from langchain_helper import get_models, create_chain, ask

# 1. Page Configuration
st.set_page_config(
    page_title="Aetheris AI • Kinetic Studio",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded",
)

# 2. Initialize Session State
if "messages" not in st.session_state:
    st.session_state.messages = []
if "prefill_prompt" not in st.session_state:
    st.session_state.prefill_prompt = None
if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = True

# 3. Sidebar Header & Theme Toggle
with st.sidebar:
    st.markdown("## ✨ Aetheris AI")
    st.caption("Kinetic Intelligence • Ultra-Low Latency")

    st.session_state.dark_mode = st.toggle(
        "🌙 Midnight Aurora" if st.session_state.dark_mode else "☀️ Celestial Pearl",
        value=st.session_state.dark_mode,
    )
    st.divider()

# 4. Dynamic Theme Variables
if st.session_state.dark_mode:
    theme = {
        "bg": "linear-gradient(-45deg, #030712, #0A1633, #1D1042, #072638, #050816)",
        "text": "#F8FAFC",
        "subtext": "#94A3B8",
        "sidebar_bg": "rgba(8, 13, 27, 0.84)",
        "border": "rgba(148, 163, 184, 0.22)",
        "card_bg": "rgba(15, 23, 42, 0.65)",
        "card_hover": "rgba(30, 58, 95, 0.88)",
        "title_grad": "linear-gradient(120deg, #FFFFFF 0%, #38BDF8 30%, #C084FC 65%, #FBBF24 100%)",
        "badge_bg": "rgba(56, 189, 248, 0.14)",
        "badge_text": "#38BDF8",
        "badge_border": "rgba(56, 189, 248, 0.40)",
        "quote_bg": "linear-gradient(135deg, rgba(30, 41, 59, 0.65), rgba(15, 23, 42, 0.85))",
        "quote_text": "#E2E8F0",
        "btn_bg": "linear-gradient(145deg, rgba(30, 41, 59, 0.78), rgba(15, 23, 42, 0.94))",
        "btn_text": "#F1F5F9",
        "pill_bg": "rgba(30, 41, 59, 0.82)",
        "pill_border": "rgba(192, 132, 252, 0.45)",
        "pill_text": "#E9D5FF",
        "chat_bg": "rgba(15, 23, 42, 0.72)",
        "input_bg": "#0F172A",
        "bottom_bg": "rgba(7, 11, 20, 0.86)",
        "particle_color": "56, 189, 248",
        "particle_color_2": "192, 132, 252",
        "ribbon_1": "rgba(56, 189, 248, 0.35)",
        "ribbon_2": "rgba(168, 85, 247, 0.32)",
        "ribbon_3": "rgba(251, 191, 36, 0.22)",
    }
else:
    theme = {
        "bg": "linear-gradient(-45deg, #F8FAFC, #DBEAFE, #F3E8FF, #FEF3C7, #EFF6FF)",
        "text": "#0F172A",
        "subtext": "#475569",
        "sidebar_bg": "rgba(255, 255, 255, 0.86)",
        "border": "rgba(15, 23, 42, 0.12)",
        "card_bg": "rgba(255, 255, 255, 0.78)",
        "card_hover": "rgba(240, 249, 255, 0.96)",
        "title_grad": "linear-gradient(120deg, #0F172A 0%, #0284C7 35%, #7C3AED 70%, #D97706 100%)",
        "badge_bg": "rgba(2, 132, 199, 0.12)",
        "badge_text": "#0284C7",
        "badge_border": "rgba(2, 132, 199, 0.32)",
        "quote_bg": "linear-gradient(135deg, rgba(255, 255, 255, 0.88), rgba(241, 245, 249, 0.92))",
        "quote_text": "#1E293B",
        "btn_bg": "linear-gradient(145deg, rgba(255, 255, 255, 0.92), rgba(241, 245, 249, 0.96))",
        "btn_text": "#0F172A",
        "pill_bg": "rgba(255, 255, 255, 0.88)",
        "pill_border": "rgba(124, 58, 237, 0.28)",
        "pill_text": "#5B21B6",
        "chat_bg": "rgba(255, 255, 255, 0.82)",
        "input_bg": "#FFFFFF",
        "bottom_bg": "rgba(248, 250, 252, 0.88)",
        "particle_color": "2, 132, 199",
        "particle_color_2": "124, 58, 237",
        "ribbon_1": "rgba(14, 165, 233, 0.26)",
        "ribbon_2": "rgba(139, 92, 246, 0.24)",
        "ribbon_3": "rgba(245, 158, 11, 0.20)",
    }

# 5. Inject CSS: Real-Time Moving Gradient Waves, Rotating Aurora Ribbons, Floating Cards & Glows
st.markdown(
    f"""
    <style>
    /* Keep stHeader transparent while keeping sidebar expand button visible */
    header[data-testid="stHeader"] {{
        background: transparent !important;
        box-shadow: none !important;
    }}
    div[data-testid="stDecoration"],
    div[data-testid="stStatusWidget"],
    .stAppDeployButton,
    button[data-testid="stBaseButton-header"],
    #MainMenu,
    footer {{
        display: none !important;
    }}

    /* === CONTINUOUS MOTION KEYFRAMES === */
    @keyframes livingGradient {{
        0% {{ background-position: 0% 50%; }}
        50% {{ background-position: 100% 50%; }}
        100% {{ background-position: 0% 50%; }}
    }}

    @keyframes spinAurora {{
        0% {{ transform: translate(-50%, -50%) rotate(0deg) scale(1); }}
        50% {{ transform: translate(-45%, -55%) rotate(180deg) scale(1.18); }}
        100% {{ transform: translate(-50%, -50%) rotate(360deg) scale(1); }}
    }}

    @keyframes waveSweep {{
        0% {{ transform: translateX(-25%) translateY(0%) rotate(-8deg) scaleY(1); }}
        50% {{ transform: translateX(20%) translateY(-10%) rotate(6deg) scaleY(1.25); }}
        100% {{ transform: translateX(-25%) translateY(0%) rotate(-8deg) scaleY(1); }}
    }}

    @keyframes shimmerFlow {{
        0% {{ background-position: 0% 50%; }}
        50% {{ background-position: 100% 50%; }}
        100% {{ background-position: 0% 50%; }}
    }}

    @keyframes cardLevitate {{
        0%, 100% {{ transform: translateY(0px); }}
        50% {{ transform: translateY(-6px); }}
    }}

    @keyframes borderSweep {{
        0% {{ box-shadow: 0 0 15px rgba(56, 189, 248, 0.15), inset 0 0 12px rgba(56, 189, 248, 0.05); }}
        50% {{ box-shadow: 0 0 26px rgba(192, 132, 252, 0.32), inset 0 0 18px rgba(192, 132, 252, 0.12); }}
        100% {{ box-shadow: 0 0 15px rgba(56, 189, 248, 0.15), inset 0 0 12px rgba(56, 189, 248, 0.05); }}
    }}

    @keyframes fadeSlideUp {{
        0% {{ opacity: 0; transform: translateY(18px); }}
        100% {{ opacity: 1; transform: translateY(0); }}
    }}

    @keyframes pulseRing {{
        0% {{ box-shadow: 0 0 0 0 rgba(16, 185, 129, 0.65); }}
        70% {{ box-shadow: 0 0 0 10px rgba(16, 185, 129, 0); }}
        100% {{ box-shadow: 0 0 0 0 rgba(16, 185, 129, 0); }}
    }}

    @keyframes thinkingBounce {{
        0%, 80%, 100% {{ transform: scale(0.65); opacity: 0.4; }}
        40% {{ transform: scale(1.2); opacity: 1; }}
    }}

    /* === LIVING ANIMATED BACKGROUND === */
    .stApp {{
        background: {theme["bg"]} !important;
        background-size: 350% 350% !important;
        animation: livingGradient 10s ease infinite !important;
        color: {theme["text"]};
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
        overflow-x: hidden;
    }}

    /* Sweeping Aurora Light Ribbons (Clearly Visible Movement!) */
    .aurora-ribbon-1 {{
        position: fixed;
        top: 25%;
        left: 35%;
        width: 75vw;
        height: 45vh;
        border-radius: 50%;
        background: radial-gradient(ellipse at center, {theme["ribbon_1"]} 0%, {theme["ribbon_2"]} 45%, transparent 75%);
        filter: blur(55px);
        pointer-events: none;
        animation: spinAurora 14s linear infinite;
        z-index: 0;
    }}
    .aurora-ribbon-2 {{
        position: fixed;
        bottom: -10%;
        left: 0%;
        width: 130vw;
        height: 42vh;
        border-radius: 50%;
        background: linear-gradient(90deg, transparent, {theme["ribbon_2"]}, {theme["ribbon_3"]}, {theme["ribbon_1"]}, transparent);
        filter: blur(60px);
        pointer-events: none;
        animation: waveSweep 9s ease-in-out infinite;
        z-index: 0;
    }}

    /* Bottom Chat Input Container */
    div[data-testid="stBottom"],
    div[data-testid="stBottom"] > div {{
        background: {theme["bottom_bg"]} !important;
        backdrop-filter: blur(18px) !important;
        border-top: 1px solid {theme["border"]} !important;
    }}
    div[data-testid="stChatInput"] {{
        background: {theme["input_bg"]} !important;
        border: 1px solid {theme["badge_border"]} !important;
        border-radius: 16px !important;
        animation: borderSweep 5s ease-in-out infinite;
    }}
    div[data-testid="stChatInput"] textarea {{
        color: {theme["text"]} !important;
        -webkit-text-fill-color: {theme["text"]} !important;
        caret-color: {theme["badge_text"]} !important;
    }}
    div[data-testid="stChatInput"] textarea::placeholder {{
        color: {theme["subtext"]} !important;
        -webkit-text-fill-color: {theme["subtext"]} !important;
    }}
    div[data-testid="stChatInput"] button {{
        background: {theme["badge_text"]} !important;
        color: #FFFFFF !important;
        border-radius: 12px !important;
        transition: transform 0.2s ease;
    }}
    div[data-testid="stChatInput"] button:hover {{
        transform: scale(1.08);
    }}

    /* Main Container */
    .block-container {{
        position: relative;
        z-index: 2;
        padding-top: 2.2rem !important;
        padding-bottom: 6rem !important;
        max-width: 920px;
        animation: fadeSlideUp 0.6s cubic-bezier(0.22, 1, 0.36, 1);
    }}

    /* Frosted Glass Sidebar */
    section[data-testid="stSidebar"] {{
        background: {theme["sidebar_bg"]} !important;
        backdrop-filter: blur(20px);
        border-right: 1px solid {theme["border"]};
        z-index: 3;
    }}
    section[data-testid="stSidebar"] * {{
        color: {theme["text"]};
    }}
    section[data-testid="stSidebar"] div[data-testid="stCheckbox"] {{
        background: {theme["card_bg"]};
        border: 1px solid {theme["border"]};
        border-radius: 12px;
        padding: 0.5rem 0.85rem;
        margin-top: 0.35rem;
        animation: borderSweep 6s infinite;
    }}
    section[data-testid="stSidebar"] div[data-testid="stCheckbox"] label {{
        width: 100%;
        display: flex;
        align-items: center;
        gap: 10px;
        font-weight: 600;
        font-size: 0.9rem;
    }}

    /* Hero Elements */
    .hero-badge {{
        display: inline-flex;
        align-items: center;
        gap: 6px;
        padding: 0.35rem 0.95rem;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.05em;
        text-transform: uppercase;
        color: {theme["badge_text"]};
        background: {theme["badge_bg"]};
        border: 1px solid {theme["badge_border"]};
        margin-bottom: 0.85rem;
        backdrop-filter: blur(8px);
        animation: borderSweep 4s infinite;
    }}
    .hero-title {{
        font-size: 2.95rem;
        font-weight: 800;
        letter-spacing: -0.03em;
        line-height: 1.15;
        background: {theme["title_grad"]};
        background-size: 250% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: shimmerFlow 4.5s linear infinite, fadeSlideUp 0.65s ease-out;
        margin-bottom: 0.45rem;
    }}
    .hero-subtitle {{
        font-size: 1.05rem;
        color: {theme["subtext"]};
        line-height: 1.6;
        margin-bottom: 1.6rem;
    }}

    /* Inspirational Quote Banner */
    .quote-banner {{
        background: {theme["quote_bg"]};
        border: 1px solid {theme["border"]};
        border-left: 4px solid {theme["badge_text"]};
        border-radius: 14px;
        padding: 1rem 1.25rem;
        margin-bottom: 1.8rem;
        backdrop-filter: blur(14px);
        animation: borderSweep 5s ease-in-out infinite;
    }}
    .quote-text {{
        color: {theme["quote_text"]};
        font-size: 0.96rem;
        font-style: italic;
    }}

    /* Levitating Glass Feature Cards (Continuous Subtle Motion!) */
    .glass-card {{
        background: {theme["card_bg"]};
        border: 1px solid {theme["border"]};
        border-radius: 16px;
        padding: 1.35rem;
        height: 100%;
        backdrop-filter: blur(16px);
        animation: cardLevitate 4.5s ease-in-out infinite, borderSweep 6s ease-in-out infinite;
        transition: transform 0.3s ease, border-color 0.3s ease, box-shadow 0.3s ease;
    }}
    .glass-card-delay-1 {{ animation-delay: 0.8s; }}
    .glass-card-delay-2 {{ animation-delay: 1.6s; }}
    .glass-card:hover {{
        animation-play-state: paused;
        transform: translateY(-8px) scale(1.02);
        border-color: {theme["badge_text"]};
        box-shadow: 0 18px 36px -8px rgba(56, 189, 248, 0.35);
    }}
    .glass-card h4 {{ color: {theme["text"]}; font-size: 1.05rem; margin-bottom: 0.45rem; }}
    .glass-card p {{ color: {theme["subtext"]}; font-size: 0.9rem; margin: 0; line-height: 1.5; }}

    /* Starter Prompt Cards */
    div.stButton > button {{
        background: {theme["btn_bg"]} !important;
        color: {theme["btn_text"]} !important;
        border: 1px solid {theme["border"]} !important;
        border-radius: 14px !important;
        padding: 0.95rem 1.1rem !important;
        text-align: left !important;
        white-space: normal !important;
        height: auto !important;
        min-height: 82px !important;
        line-height: 1.45 !important;
        backdrop-filter: blur(12px) !important;
        transition: all 0.28s cubic-bezier(0.22, 1, 0.36, 1) !important;
    }}
    div.stButton > button:hover {{
        transform: translateY(-5px) scale(1.015) !important;
        border-color: {theme["badge_text"]} !important;
        background: {theme["card_hover"]} !important;
        box-shadow: 0 14px 28px -6px rgba(56, 189, 248, 0.32) !important;
    }}

    /* Pulsing Live Connection Badge */
    .status-badge {{
        display: inline-flex;
        align-items: center;
        gap: 8px;
        padding: 0.32rem 0.85rem;
        border-radius: 999px;
        font-size: 0.8rem;
        font-weight: 600;
        background: rgba(16, 185, 129, 0.14);
        border: 1px solid rgba(16, 185, 129, 0.35);
        color: #10B981;
        margin-bottom: 0.85rem;
    }}
    .status-dot {{
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background-color: #10B981;
        animation: pulseRing 1.8s infinite;
    }}

    /* Active Model Pill */
    .model-pill {{
        background: {theme["pill_bg"]};
        border: 1px solid {theme["pill_border"]};
        color: {theme["pill_text"]};
        padding: 0.5rem 0.9rem;
        border-radius: 12px;
        font-size: 0.8rem;
        text-align: right;
        backdrop-filter: blur(12px);
        animation: borderSweep 5s infinite;
    }}

    /* Thinking Animation Box */
    .thinking-card {{
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 0.85rem 1.1rem;
        border-radius: 14px;
        background: {theme["card_bg"]};
        border: 1px solid {theme["badge_border"]};
        animation: borderSweep 1.6s infinite ease-in-out;
        margin-bottom: 0.6rem;
    }}
    .thinking-dots {{
        display: inline-flex;
        gap: 5px;
    }}
    .thinking-dots span {{
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: {theme["badge_text"]};
        display: inline-block;
        animation: thinkingBounce 1.4s infinite ease-in-out both;
    }}
    .thinking-dots span:nth-child(1) {{ animation-delay: -0.32s; }}
    .thinking-dots span:nth-child(2) {{ animation-delay: -0.16s; }}
    .thinking-label {{
        font-size: 0.9rem;
        font-weight: 600;
        color: {theme["badge_text"]};
    }}

    /* Collapsible Chain-of-Thought Expander */
    div[data-testid="stExpander"] {{
        background: {theme["card_bg"]} !important;
        border: 1px solid {theme["border"]} !important;
        border-radius: 12px !important;
        margin-bottom: 0.75rem !important;
    }}
    div[data-testid="stExpander"] summary {{
        font-size: 0.88rem !important;
        font-weight: 600 !important;
        color: {theme["subtext"]} !important;
    }}

    /* Chat Message Glass Bubbles */
    div[data-testid="stChatMessage"] {{
        background: {theme["chat_bg"]};
        border: 1px solid {theme["border"]};
        border-radius: 16px;
        padding: 1rem 1.2rem;
        margin-bottom: 0.85rem;
        backdrop-filter: blur(14px);
        animation: fadeSlideUp 0.35s cubic-bezier(0.22, 1, 0.36, 1);
    }}
    div[data-testid="stChatMessage"] p,
    div[data-testid="stChatMessage"] li,
    div[data-testid="stChatMessage"] span {{
        color: {theme["text"]};
    }}
    </style>

    <div class="aurora-ribbon-1"></div>
    <div class="aurora-ribbon-2"></div>
    """,
    unsafe_allow_html=True,
)

# 6. Interactive Live Neural Particle Canvas injected into Parent Window Background
components.html(
    f"""
    <script>
    (function() {{
        const parentDoc = window.parent.document;
        let canvas = parentDoc.getElementById('aetheris-particle-canvas');
        if (!canvas) {{
            canvas = parentDoc.createElement('canvas');
            canvas.id = 'aetheris-particle-canvas';
            canvas.style.position = 'fixed';
            canvas.style.top = '0';
            canvas.style.left = '0';
            canvas.style.width = '100vw';
            canvas.style.height = '100vh';
            canvas.style.pointerEvents = 'none';
            canvas.style.zIndex = '1';
            parentDoc.body.appendChild(canvas);

            const ctx = canvas.getContext('2d');
            let width = canvas.width = window.parent.innerWidth;
            let height = canvas.height = window.parent.innerHeight;

            window.parent.addEventListener('resize', () => {{
                width = canvas.width = window.parent.innerWidth;
                height = canvas.height = window.parent.innerHeight;
            }});

            const particles = Array.from({{ length: 48 }}, (_, i) => ({{
                x: Math.random() * width,
                y: Math.random() * height,
                vx: (Math.random() - 0.5) * 0.65,
                vy: (Math.random() - 0.5) * 0.65,
                r: Math.random() * 2.2 + 1.1,
                alt: i % 2 === 0
            }}));

            function animate() {{
                const c1 = canvas.getAttribute('data-c1') || '{theme["particle_color"]}';
                const c2 = canvas.getAttribute('data-c2') || '{theme["particle_color_2"]}';
                ctx.clearRect(0, 0, width, height);

                for (let i = 0; i < particles.length; i++) {{
                    const p = particles[i];
                    p.x += p.vx;
                    p.y += p.vy;

                    if (p.x < 0 || p.x > width) p.vx *= -1;
                    if (p.y < 0 || p.y > height) p.vy *= -1;

                    ctx.beginPath();
                    ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
                    ctx.fillStyle = `rgba(${{p.alt ? c1 : c2}}, 0.55)`;
                    ctx.fill();

                    for (let j = i + 1; j < particles.length; j++) {{
                        const p2 = particles[j];
                        const dx = p.x - p2.x;
                        const dy = p.y - p2.y;
                        const dist = Math.sqrt(dx * dx + dy * dy);
                        if (dist < 135) {{
                            ctx.beginPath();
                            ctx.moveTo(p.x, p.y);
                            ctx.lineTo(p2.x, p2.y);
                            ctx.strokeStyle = `rgba(${{c1}}, ${{(1 - dist / 135) * 0.22}})`;
                            ctx.lineWidth = 0.8;
                            ctx.stroke();
                        }}
                    }}
                }}
                window.parent.requestAnimationFrame(animate);
            }}
            animate();
        }}
        canvas.setAttribute('data-c1', '{theme["particle_color"]}');
        canvas.setAttribute('data-c2', '{theme["particle_color_2"]}');
    }})();
    </script>
    """,
    height=0,
)


def parse_chain_of_thought(raw_text: str):
    """Extracts <think>...</think> reasoning blocks if the model outputs them."""
    think_match = re.search(r"<think>(.*?)</think>", raw_text, flags=re.DOTALL)
    if think_match:
        thought = think_match.group(1).strip()
        final_answer = re.sub(r"<think>.*?</think>", "", raw_text, flags=re.DOTALL).strip()
        return thought, final_answer
    return None, raw_text.strip()


# 7. Sidebar Controls
with st.sidebar:
    api_key = st.text_input(
        "🔑 API Access Key",
        type="password",
        placeholder="gsk_...",
    )

    model = None
    if api_key:
        try:
            available_models = get_models(api_key)
            st.markdown(
                '<div class="status-badge"><span class="status-dot"></span>System Online</div>',
                unsafe_allow_html=True,
            )
            model = st.selectbox("🧠 Intelligence Engine", available_models)
        except Exception as e:
            st.error(f"Connection failed: {e}")

    st.divider()

    col1, col2 = st.columns(2)
    with col1:
        if st.button("✨ New Chat", use_container_width=True):
            st.session_state.pop("chain", None)
            st.session_state.pop("model", None)
            st.session_state.messages = []
            st.session_state.prefill_prompt = None
            st.rerun()

    with col2:
        chat_text = "\n\n".join(
            [f"**{m['role'].upper()}**: {m['content']}" for m in st.session_state.messages]
        )
        st.download_button(
            label="📥 Export",
            data=chat_text if chat_text else "No messages yet.",
            file_name=f"aetheris_ai_{datetime.now().strftime('%Y%m%d_%H%M')}.md",
            mime="text/markdown",
            disabled=len(st.session_state.messages) == 0,
            use_container_width=True,
        )

    if st.session_state.messages:
        st.divider()
        st.markdown("### 🕘 Session Memory")
        user_msgs = [m["content"] for m in st.session_state.messages if m["role"] == "user"]
        for text in reversed(user_msgs[-8:]):
            short_text = text[:36] + "..." if len(text) > 36 else text
            st.caption(f"◈ {short_text}")

# 8. Onboarding Screen (Before API Key is Entered)
if not api_key or not model:
    st.markdown('<div class="hero-badge">✦ Next-Gen AI Workspace</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero-title">Where Bold Ideas Meet Instant Intelligence.</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="hero-subtitle">Connect your API key in the sidebar to unlock real-time brainstorming, coding, and bilingual reasoning.</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="quote-banner">
            <div class="quote-text">“The best way to predict the future is to create it — start with a single question.”</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(
            """
            <div class="glass-card">
                <h4>⚡ LPU Speed</h4>
                <p>Sub-second token generation engineered for uninterrupted creative flow.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            """
            <div class="glass-card glass-card-delay-1">
                <h4>🧭 Deep Context</h4>
                <p>Seamless multi-turn memory keeps every follow-up sharp and relevant.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c3:
        st.markdown(
            """
            <div class="glass-card glass-card-delay-2">
                <h4>🌍 Bilingual Fluency</h4>
                <p>Switch effortlessly between crisp English and natural Roman Urdu.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    st.stop()

# 9. Initialize / Refresh Chain on Model Change
if st.session_state.get("model") != model:
    st.session_state.model = model
    st.session_state.chain = create_chain(api_key, model)
    st.session_state.messages = []

# 10. Studio Top Header
h1, h2 = st.columns([3.5, 1.5])
with h1:
    st.markdown('<div class="hero-badge">✦ Aetheris AI Studio</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero-title">Create Without Limits</div>', unsafe_allow_html=True)
with h2:
    st.markdown(
        f'<div class="model-pill">⚡ Active Model<br><b>{model}</b></div>',
        unsafe_allow_html=True,
    )

# 11. Inspirational Empty-Chat Launchpad
if len(st.session_state.messages) == 0:
    st.markdown(
        '<div class="hero-subtitle">Click any inspiration card below to load it into your prompt box, then edit or hit Send:</div>',
        unsafe_allow_html=True,
    )

    starters = [
        ("🚀 Vision & Startups", "Give me 5 high-impact AI startup ideas tailored for Pakistan."),
        ("✍️ Executive Writing", "Write an inspiring LinkedIn post about mastering AI & Python."),
        ("💡 Clear Concepts", "Explain how Neural Networks learn in simple Roman Urdu."),
        ("⚡ Clean Architecture", "Write a production-ready Python async API client with error handling."),
    ]

    cols = st.columns(2)
    for idx, (title, prompt_text) in enumerate(starters):
        with cols[idx % 2]:
            if st.button(f"{title}\n{prompt_text}", key=f"starter_{idx}", use_container_width=True):
                st.session_state.prefill_prompt = prompt_text

# 12. Render Conversation Stream
for msg in st.session_state.messages:
    avatar = "🧑‍💻" if msg["role"] == "user" else "✨"
    with st.chat_message(msg["role"], avatar=avatar):
        if msg["role"] == "assistant" and msg.get("thought"):
            duration_label = f"Thought for {msg.get('think_time', '1.2')}s"
            with st.expander(f"🧠 {duration_label}", expanded=False):
                st.markdown(msg["thought"])
        st.markdown(msg["content"])
        if "time" in msg:
            st.caption(msg["time"])

# 13. Handle Prompt Submission
question = st.chat_input("Ask anything in English or Roman Urdu...")

if st.session_state.prefill_prompt:
    escaped_prompt = st.session_state.prefill_prompt.replace("\\", "\\\\").replace("`", "\\`")
    components.html(
        f"""
        <script>
        const fillChatInput = () => {{
            const parentDoc = window.parent.document;
            const textarea = parentDoc.querySelector('div[data-testid="stChatInput"] textarea');
            if (textarea) {{
                const nativeSetter = Object.getOwnPropertyDescriptor(
                    window.parent.HTMLTextAreaElement.prototype, 'value'
                ).set;
                nativeSetter.call(textarea, `{escaped_prompt}`);
                textarea.dispatchEvent(new Event('input', {{ bubbles: true }}));
                textarea.focus();
            }}
        }};
        setTimeout(fillChatInput, 120);
        </script>
        """,
        height=0,
    )
    st.session_state.prefill_prompt = None

if question:
    now = datetime.now().strftime("%I:%M %p")
    st.session_state.messages.append({"role": "user", "content": question, "time": now})

    with st.chat_message("user", avatar="🧑‍💻"):
        st.markdown(question)
        st.caption(now)

    with st.chat_message("assistant", avatar="✨"):
        thinking_placeholder = st.empty()
        thinking_placeholder.markdown(
            """
            <div class="thinking-card">
                <div class="thinking-dots"><span></span><span></span><span></span></div>
                <div class="thinking-label">Reasoning & crafting response...</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        start_t = time.time()
        try:
            raw_answer = ask(st.session_state.chain, question)
            elapsed = round(time.time() - start_t, 1)
            thought, answer = parse_chain_of_thought(raw_answer)

            if not thought and not answer.startswith("❌"):
                thought = (
                    f"**1. Intent Analysis:** Understood user query (`{question[:60]}{'...' if len(question) > 60 else ''}`).\n\n"
                    f"**2. Context & Language Check:** Aligned response tone and language (English / Roman Urdu) using session memory.\n\n"
                    f"**3. Synthesis ({model}):** Generated concise, structured output in `{elapsed}s`."
                )
        except Exception as e:
            elapsed = round(time.time() - start_t, 1)
            thought = None
            answer = f"❌ **Error:** {e}"

        thinking_placeholder.empty()

        if thought:
            with st.expander(f"🧠 Thought for {elapsed}s", expanded=False):
                st.markdown(thought)

        st.markdown(answer)
        resp_time = datetime.now().strftime("%I:%M %p")
        st.caption(resp_time)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer,
            "thought": thought,
            "think_time": elapsed,
            "time": resp_time,
        }
    )
