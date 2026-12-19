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

# ===== FULL SCREEN FITNESS BANNER (LANDING PAGE) =====

if "show_dashboard" not in st.session_state:
    st.session_state.show_dashboard = False

if not st.session_state.show_dashboard:
    banner_path = find_asset(TAB_BACKGROUNDS["Goal"])
    image_base64 = get_base64_image(banner_path)

    if image_base64:
        bg_style = (
            f"background-image: linear-gradient(rgba(8, 7, 17, 0.50), rgba(8, 7, 17, 0.85)), "
            f"url('data:image/jpeg;base64,{image_base64}');"
        )
    else:
        bg_style = (
            "background: radial-gradient(circle at 50% 30%, rgba(139, 53, 255, 0.40), transparent 65%), "
            "linear-gradient(180deg, #080711 0%, #140e29 100%);"
        )

    st.markdown(f"""
    <style>
    /* إخفاء جميع قوائم وشرائط Streamlit */
    #MainMenu, footer, header, [data-testid="stToolbar"], [data-testid="stDecoration"] {{
        display: none !important;
    }}

    /* جعل البانر يغطي الشاشة بالكامل 100% بدون هوامش */
    html, body, [data-testid="stAppViewContainer"], .stApp {{
        height: 100vh !important;
        width: 100vw !important;
        margin: 0 !important;
        padding: 0 !important;
        overflow: hidden !important;
        {bg_style}
        background-size: cover !important;
        background-position: center center !important;
        background-repeat: no-repeat !important;
    }}

    .block-container {{
        height: 100vh !important;
        max-width: 100% !important;
        padding: 0 20px !important;
        margin: 0 !important;
        display: flex !important;
        flex-direction: column !important;
        justify-content: center !important;
        align-items: center !important;
    }}

    .hero-content {{
        text-align: center;
        max-width: 950px;
        margin-bottom: 30px;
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
        font-size: clamp(34px, 6.5vw, 76px);
        font-weight: 900;
        line-height: 1.12;
        margin: 22px 0;
        text-shadow: 0 0 30px rgba(139, 53, 255, 0.85);
    }}

    .hero-title span {{
        color: #c084fc;
    }}

    .hero-description {{
        color: #e2e8f0;
        font-size: clamp(16px, 2.5vw, 21px);
        line-height: 1.6;
        max-width: 680px;
        margin: 0 auto;
    }}

    /* تجميل زر الدخول في منتصف الشاشة */
    div.stButton {{
        display: flex;
        justify-content: center;
        width: 100%;
    }}

    div.stButton > button {{
        background: linear-gradient(90deg, #7828d9, #bd65ff) !important;
        color: white !important;
        border: 1px solid #e0b8ff !important;
        border-radius: 14px !important;
        padding: 16px 42px !important;
        font-size: 19px !important;
        font-weight: 800 !important;
        letter-spacing: 1px;
        box-shadow: 0 0 35px rgba(135, 53, 255, 0.7) !important;
        transition: all 0.3s ease !important;
    }}

    div.stButton > button:hover {{
        background: linear-gradient(90deg, #9333ea, #d946ef) !important;
        border-color: #ffffff !important;
        transform: scale(1.03);
        box-shadow: 0 0 45px rgba(189, 101, 255, 0.9) !important;
    }}
    </style>

    <div class="hero-content">
        <div class="hero-tag">✦ YOUR PERSONAL AI FITNESS COACH ✦</div>
        <div class="hero-title">
            TRANSFORM YOUR BODY<br>
            <span>WITH ARTIFICIAL INTELLIGENCE</span>
        </div>
        <div class="hero-description">
            Train smarter. Eat better.<br>
            Track your calories and achieve your fitness goals.
        </div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("START YOUR JOURNEY →"):
        st.session_state.show_dashboard = True
        st.rerun()

    st.stop()

# ===== END FULL SCREEN BANNER =====


def inject_theme_css(bg_image_file):
    encoded_bg = get_base64_image(bg_image_file)
    if encoded_bg:
        bg_layer = (
            f'linear-gradient(135deg, rgba(9, 8, 22, 0.84) 0%, rgba(18, 12, 38, 0.78) 50%, rgba(9, 8, 22, 0.90) 100%), '
            f'url("data:image/jpeg;base64,{encoded_bg}")'
        )
    else:
        bg_layer = (
            "radial-gradient(circle at 15% 15%, rgba(124, 58, 237, 0.25), transparent 45%),"
            " radial-gradient(circle at 85% 20%, rgba(217, 70, 239, 0.16), transparent 40%),"
            " linear-gradient(180deg, #0b0a1a 0%, #120f26 100%)"
        )

    st.markdown(
        f"""
        <style>
        #MainMenu, footer, header {{
            visibility: hidden;
        }}
        .stApp {{
            background-image: {bg_layer};
            background-size: cover;
            background-position: center center;
            background-attachment: fixed;
            background-repeat: no-repeat;
            color: #f3f4f6;
        }}
        .block-container {{
            padding-top: 1.4rem;
            padding-bottom: 3rem;
            max-width: 1280px;
        }}
        .dash-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 14px;
            background: rgba(20, 17, 42, 0.72);
            backdrop-filter: blur(14px);
            -webkit-backdrop-filter: blur(14px);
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
            white-space: nowrap;
        }}
        .kpi-card {{
            background: rgba(22, 19, 46, 0.72);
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
        div[data-testid="stForm"], .stForm {{
            background: rgba(20, 17, 42, 0.72) !important;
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
        """,
        unsafe_allow_html=True,
    )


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

bg_path = find_asset(TAB_BACKGROUNDS[st.session_state.active_tab])
inject_theme_css(bg_path)

total_eaten = sum(m["calories"] for m in st.session_state.meals)
total_protein = sum(m["protein"] for m in st.session_state.meals)
total_burned = sum(w["burned"] for w in st.session_state.workouts)
remaining = st.session_state.target_calories - total_eaten + total_burned

st.markdown(
    """
    <div class="dash-header">
        <div>
