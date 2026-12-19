import base64
import os
import streamlit as st

st.set_page_config(
    page_title="Daily Fitness & Calorie Planner",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def get_base64_image(image_file):
    if not image_file or not os.path.exists(image_file):
        return None
    try:
        with open(image_file, "rb") as f:
            return base64.b64encode(f.read()).decode()
    except Exception:
        return None


def find_asset(candidates):
    for path in candidates:
        if os.path.exists(path):
            return path
    return None


TAB_BACKGROUNDS = {
    "Goal": ["banner.jpg", "assets/banner.jpg"],
    "Meals": ["calories_card.jpg", "assets/calories_card.jpg"],
    "Workouts": ["run_card.jpg", "assets/run_card.jpg"],
    "Steps": ["steps_card.jpg", "assets/steps_card.jpg"],
    "Water": ["water_card.jpg", "assets/water_card.jpg"],
    "Summary": ["summary_card.jpg", "assets/summary_card.jpg"],
}

if "active_tab" not in st.session_state:
    st.session_state.active_tab = "Goal"
if "target_calories" not in st.session_state:
    st.session_state.target_calories = 2500
if "meals" not in st.session_state:
    st.session_state.meals = []
if "workouts" not in st.session_state:
    st.session_state.workouts = []
if "steps" not in st.session_state:
    st.session_state.steps = 0
if "water" not in st.session_state:
    st.session_state.water = 0.0
if "weight" not in st.session_state:
    st.session_state.weight = 75

# Prepare top banner background
banner_path = find_asset(TAB_BACKGROUNDS["Goal"])
banner_base64 = get_base64_image(banner_path)

if banner_base64:
    hero_bg = (
        f"background-image: linear-gradient(rgba(8, 7, 17, 0.45), rgba(8, 7, 17, 0.88)), "
        f"url('data:image/jpeg;base64,{banner_base64}');"
    )
else:
    hero_bg = (
        "background: radial-gradient(circle at 50% 30%, rgba(139, 53, 255, 0.40), transparent 65%), "
        "linear-gradient(180deg, #080711 0%, #140e29 100%);"
    )

# Inject all CSS styles
st.markdown(
    f"""
    <style>
    html {{
        scroll-behavior: smooth;
    }}
    #MainMenu, footer, header {{
        visibility: hidden;
    }}
    .stApp {{
        background: radial-gradient(circle at 15% 15%, rgba(124, 58, 237, 0.22), transparent 45%),
                    radial-gradient(circle at 85% 20%, rgba(217, 70, 239, 0.14), transparent 40%),
                    linear-gradient(180deg, #080711 0%, #120f26 100%);
        color: #f3f4f6;
    }}
    .block-container {{
        padding-top: 0 !important;
        padding-bottom: 3rem;
        max-width: 1280px;
    }}

    /* Top Full-Screen Hero Banner */
    .hero-banner {{
        width: 100%;
        min-height: 92vh;
        {hero_bg}
        background-size: cover;
        background-position: center center;
        border-radius: 0 0 28px 28px;
        border-bottom: 1px solid rgba(168, 85, 247, 0.35);
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        text-align: center;
        padding: 40px 20px;
        margin-bottom: 35px;
        box-shadow: 0 15px 40px rgba(0, 0, 0, 0.5);
    }}
    .hero-tag {{
        display: inline-block;
        background: rgba(168, 85, 247, 0.18);
        border: 1px solid rgba(215, 165, 255, 0.45);
        padding: 7px 20px;
        border-radius: 999px;
        color: #e2bfff;
        letter-spacing: 3px;
        font-size: clamp(11px, 2vw, 14px);
        font-weight: bold;
        backdrop-filter: blur(8px);
    }}
    .hero-title {{
        color: #ffffff;
        font-size: clamp(32px, 6vw, 68px);
        font-weight: 900;
        line-height: 1.15;
        margin: 20px 0;
        text-shadow: 0 0 28px rgba(139, 53, 255, 0.85);
    }}
    .hero-title span {{
        color: #c084fc;
    }}
    .hero-description {{
        color: #e2e8f0;
        font-size: clamp(16px, 2.5vw, 20px);
        line-height: 1.6;
        max-width: 650px;
        margin: 0 auto 30px auto;
    }}
    .scroll-btn {{
        display: inline-block;
        background: linear-gradient(90deg, #7828d9, #bd65ff);
        color: #ffffff !important;
        text-decoration: none !important;
        border: 1px solid #e0b8ff;
        border-radius: 14px;
        padding: 15px 38px;
        font-size: 18px;
        font-weight: 800;
        letter-spacing: 1px;
        box-shadow: 0 0 30px rgba(135, 53, 255, 0.7);
        transition: all 0.3s ease;
    }}
    .scroll-btn:hover {{
        background: linear-gradient(90deg, #9333ea, #d946ef);
        transform: translateY(-2px);
        box-shadow: 0 0 40px rgba(189, 101, 255, 0.9);
    }}

    /* Dashboard Styling */
    .dash-header {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 14px;
        background: rgba(20, 17, 42, 0.78);
        backdrop-filter: blur(14px);
        border: 1px solid rgba(168, 85, 247, 0.30);
        border-radius: 18px;
        padding: 18px 24px;
        margin-bottom: 18px;
        box-shadow: 0 12px 32px rgba(0, 0, 0, 0.38);
    }}
    .dash-title {{
        font-size: clamp(22px, 4vw, 30px);
        font-weight: 800;
        margin: 0;
        color: #ffffff;
    }}
    .dash-subtitle {{
        font-size: 14px;
        color: #c4c2dc;
        margin: 4px 0 0 0;
    }}
    .badge-pill {{
        background: linear-gradient(90deg, #7c3aed, #c026d3);
        color: #ffffff;
        padding: 8px 16px;
        border-radius: 999px;
        font-size: 13px;
        font-weight: 700;
    }}
    .kpi-card {{
        background: rgba(22, 19, 46, 0.78);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(168, 85, 247, 0.28);
        border-radius: 16px;
        padding: 18px 20px;
        margin-bottom: 16px;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.30);
    }}
    .kpi-label {{
        font-size: 13px;
        color: #b4b2d1;
        margin-bottom: 6px;
    }}
    .kpi-value {{
        font-size: 28px;
        font-weight: 800;
        color: #ffffff;
        margin: 0;
    }}
    .kpi-sub {{
        font-size: 12px;
        color: #d8b4fe;
        margin-top: 6px;
    }}
    .visual-card {{
        border-radius: 20px;
        overflow: hidden;
        border: 1px solid rgba(168, 85, 247, 0.4);
        box-shadow: 0 12px 32px rgba(0, 0, 0, 0.45);
        margin-bottom: 16px;
        background: #14112a;
    }}
    .visual-card img {{
        width: 100%;
        display: block;
    }}
    div[data-testid="stForm"], .stForm {{
        background: rgba(20, 17, 42, 0.78) !important;
        backdrop-filter: blur(14px) !important;
        border: 1px solid rgba(168, 85, 247, 0.28) !important;
        border-radius: 16px !important;
        padding: 22px !important;
    }}
    div[data-testid="stFormSubmitButton"] button, .stButton > button {{
        background: linear-gradient(90deg, #7c3aed 0%, #a855f7 60%, #d946ef 100%) !important;
        color: #ffffff !important;
        font-weight: 700 !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 9px 18px !important;
        width: 100%;
    }}
    div[data-testid="stFormSubmitButton"] button {{
        width: auto;
        padding: 10px 24px !important;
    }}
    </style>

    <!-- Top Hero Banner -->
    <div class="hero-banner">
        <div class="hero-tag">✦ YOUR PERSONAL AI FITNESS COACH ✦</div>
        <div class="hero-title">
            TRANSFORM YOUR BODY<br>
            <span>WITH ARTIFICIAL INTELLIGENCE</span>
        </div>
        <div class="hero-description">
            Train smarter. Eat better.<br>
            Track your calories and achieve your fitness goals.
        </div>
        <a href="#dashboard-start" class="scroll-btn">START YOUR JOURNEY ↓</a>
    </div>

    <div id="dashboard-start"></div>
    """,
    unsafe_allow_html=True,
)


def render_tab_card(tab_key):
    img_path = find_asset(TAB_BACKGROUNDS[tab_key])
    img_b64 = get_base64_image(img_path)
    if img_b64:
        st.markdown(
            f'<div class="visual-card"><img src="data:image/jpeg;base64,{img_b64}" alt="{tab_key} Card"></div>',
            unsafe_allow_html=True,
        )


# Calculate Totals
total_eaten = sum(m["calories"] for m in st.session_state.meals)
total_protein = sum(m["protein"] for m in st.session_state.meals)
total_burned = sum(w["burned"] for w in st.session_state.workouts)
remaining = st.session_state.target_calories - total_eaten + total_burned

# Header
st.markdown(
    """
    <div class="dash-header">
        <div>
            <h1 class="dash-title">Daily Fitness &amp; Calorie Planner</h1>
            <p class="dash-subtitle">Personal Health, Nutrition &amp; Workout Dashboard</p>
        </div>
        <div class="badge-pill">FitAI Dark Glass</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Top KPI Row
k1, k2, k3, k4 = st.columns(4)
with k1:
    st.markdown(
        f'<div class="kpi-card"><div class="kpi-label">Calories Today</div><div class="kpi-value">{total_eaten:,}</div><div class="kpi-sub">Goal: {st.session_state.target_calories:,} kcal</div></div>',
        unsafe_allow_html=True,
    )
with k2:
    st.markdown(
        f'<div class="kpi-card"><div class="kpi-label">Current Weight</div><div class="kpi-value">{st.session_state.weight} kg</div><div class="kpi-sub">Biometric baseline</div></div>',
        unsafe_allow_html=True,
    )
with k3:
    st.markdown(
        f'<div class="kpi-card"><div class="kpi-label">Workouts Logged</div><div class="kpi-value">{len(st.session_state.workouts)}</div><div class="kpi-sub">{total_burned:,} kcal burned</div></div>',
        unsafe_allow_html=True,
    )
with k4:
    st.markdown(
        f'<div class="kpi-card"><div class="kpi-label">Remaining Balance</div><div class="kpi-value">{remaining:,}</div><div class="kpi-sub">Protein: {total_protein} g</div></div>',
        unsafe_allow_html=True,
    )

# Navigation Tabs
nav_cols = st.columns(6)
