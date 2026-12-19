import base64
import os
import streamlit as st

st.set_page_config(
    page_title="Daily Fitness & Calorie Planner",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ===== FULL SCREEN FITNESS LANDING PAGE =====

if "show_dashboard" not in st.session_state:
    st.session_state.show_dashboard = False

if not st.session_state.show_dashboard:

    image_base64 = get_base64_image("banner.jpg")

    st.markdown("""
    <style>
    #MainMenu, footer, header {
        visibility: hidden;
    }

    .stApp {
        background: #080711;
    }

    .block-container {
        padding: 0 !important;
        max-width: 100% !important;
    }

    .hero-full {
        min-height: 100vh;
        width: 100%;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        text-align: center;
        background-position: center;
        background-size: cover;
        background-repeat: no-repeat;
        position: relative;
        padding: 30px;
        box-sizing: border-box;
    }

    .hero-content {
        position: relative;
        z-index: 2;
        max-width: 1000px;
    }

    .hero-tag {
        color: #d7a5ff;
        letter-spacing: 5px;
        font-size: 15px;
        font-weight: bold;
    }

    .hero-title {
        color: white;
        font-size: clamp(38px, 6vw, 75px);
        font-weight: 900;
        line-height: 1.15;
        margin: 25px 0;
        text-shadow: 0 0 25px #8b35ff;
    }

    .hero-title span {
        color: #bd78ff;
    }

    .hero-description {
        color: #eeeeee;
        font-size: 20px;
        line-height: 1.7;
    }

    div.stButton {
        display: flex;
        justify-content: center;
        margin-top: -130px;
        position: relative;
        z-index: 5;
    }

    div.stButton > button {
        background: linear-gradient(90deg,
        #7828d9, #bd65ff);
        color: white;
        border: 1px solid #d5a4ff;
        border-radius: 14px;
        padding: 16px 45px;
        font-size: 19px;
        font-weight: bold;
        box-shadow: 0 0 30px #8735ff;
    }

    div.stButton > button:hover {
        background: #a64cff;
        color: white;
        border: 1px solid white;
    }
    </style>
    """, unsafe_allow_html=True)

    if image_base64:
        st.markdown(f"""
        <div class="hero-full"
        style="background-image:
        linear-gradient(
        rgba(5,3,12,0.48),
        rgba(5,3,12,0.72)
        ),
        url('data:image/jpeg;base64,{image_base64}');">

            <div class="hero-content">

                <div class="hero-tag">
                ✦ YOUR PERSONAL AI FITNESS COACH ✦
                </div>

                <div class="hero-title">
                TRANSFORM YOUR BODY
                <br>
                <span>WITH ARTIFICIAL INTELLIGENCE</span>
                </div>

                <div class="hero-description">
                Train smarter. Eat better.
                <br>
                Track your calories and achieve your fitness goals.
                </div>

            </div>
        </div>
        """, unsafe_allow_html=True)

    else:
        st.error("Banner image not found!")

    _, center, _ = st.columns([1, 2, 1])

    with center:
        if st.button("START YOUR JOURNEY →",
                     use_container_width=True):
            st.session_state.show_dashboard = True
            st.rerun()

    st.stop()

# ===== END LANDING PAGE =====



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
            font-size: 30px;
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
            <h1 class="dash-title">Daily Fitness &amp; Calorie Planner</h1>
            <p class="dash-subtitle">Personal Health, Nutrition &amp; Workout Dashboard</p>
        </div>
        <div class="badge-pill">FitAI Dark Glass</div>
    </div>
    """,
    unsafe_allow_html=True,
)

k1, k2, k3, k4 = st.columns(4)
with k1:
  st.markdown(
      f"""<div class="kpi-card"><div class="kpi-label">Calories Today</div><div class="kpi-value">{total_eaten:,}</div><div class="kpi-sub">Goal: {st.session_state.target_calories:,} kcal</div></div>""",
      unsafe_allow_html=True,
  )
with k2:
  st.markdown(
      f"""<div class="kpi-card"><div class="kpi-label">Current Weight</div><div class="kpi-value">{st.session_state.weight} kg</div><div class="kpi-sub">Biometric baseline</div></div>""",
      unsafe_allow_html=True,
  )
with k3:
  st.markdown(
      f"""<div class="kpi-card"><div class="kpi-label">Workouts Logged</div><div class="kpi-value">{len(st.session_state.workouts)}</div><div class="kpi-sub">{total_burned:,} kcal burned</div></div>""",
      unsafe_allow_html=True,
  )
with k4:
  st.markdown(
      f"""<div class="kpi-card"><div class="kpi-label">Remaining Balance</div><div class="kpi-value">{remaining:,}</div><div class="kpi-sub">Protein: {total_protein} g</div></div>""",
      unsafe_allow_html=True,
  )

nav_cols = st.columns(6)
for i, tab_name in enumerate(TAB_BACKGROUNDS.keys()):
  with nav_cols[i]:
    label = f"● {tab_name}" if st.session_state.active_tab == tab_name else tab_name
    if st.button(label, key=f"nav_{tab_name}"):
      st.session_state.active_tab = tab_name
      st.rerun()

st.markdown("<br>", unsafe_allow_html=True)
current_tab = st.session_state.active_tab

if current_tab == "Goal":
  st.subheader("Goal Calculator")
  with st.form("calc_form"):
    col1, col2 = st.columns(2)
    with col1:
      weight = st.number_input("Weight (kg)", min_value=30, max_value=250, value=st.session_state.weight)
      age = st.number_input("Age", min_value=10, max_value=100, value=20)
    with col2:
      height = st.number_input("Height (cm)", min_value=100, max_value=250, value=180)
      gender = st.radio("Gender", ["Male", "Female"], horizontal=True)
    activity = st.selectbox(
        "Activity Level",
        ["Sedentary", "Lightly active", "Moderately active", "Very active", "Extra active"],
        index=2,
    )
    goal = st.radio(
        "Goal",
        ["Maintain Weight", "Lose Weight (-500 kcal)", "Gain Muscle (+500 kcal)"],
    )
    if st.form_submit_button("Calculate Target"):
      st.session_state.weight = weight
      bmr = (10 * weight + 6.25 * height - 5 * age + 5) if gender == "Male" else (10 * weight + 6.25 * height - 5 * age - 161)
      multipliers = {"Sedentary": 1.2, "Lightly active": 1.375, "Moderately active": 1.55, "Very active": 1.725, "Extra active": 1.9}
      tdee = bmr * multipliers[activity]
      st.session_state.target_calories = int(tdee - 500) if "Lose" in goal else int(tdee + 500) if "Gain" in goal else int(tdee)
      st.success(f"Daily Target updated: {st.session_state.target_calories} kcal")

elif current_tab == "Meals":
  st.subheader("Log Your Meals")
  with st.form("meal_form"):
    c1, c2, c3 = st.columns(3)
    meal_name = c1.text_input("Meal Name", placeholder="e.g. Chicken & Rice")
    meal_cals = c2.number_input("Calories (kcal)", min_value=0, value=450)
    meal_protein = c3.number_input("Protein (g)", min_value=0, value=35)
    if st.form_submit_button("Add Meal") and meal_name.strip():
      st.session_state.meals.append({"name": meal_name.strip(), "calories": meal_cals, "protein": meal_protein})
      st.rerun()

  if st.session_state.meals:
    st.markdown("### Today's Meals")
    for idx, m in enumerate(st.session_state.meals):
      col_a, col_b = st.columns([6, 1])
      col_a.write(f"- **{m['name']}**: {m['calories']} kcal | {m['protein']}g protein")
      if col_b.button("Remove", key=f"del_meal_{idx}"):
        st.session_state.meals.pop(idx)
        st.rerun()

elif current_tab == "Workouts":
  st.subheader("Workouts & Training")
  with st.form("workout_form"):
    c1, c2, c3 = st.columns(3)
    workout_name = c1.text_input("Exercise", placeholder="e.g. Running")
    duration = c2.number_input("Duration (min)", min_value=1, value=30)
    burned = c3.number_input("Calories Burned", min_value=0, value=250)
    if st.form_submit_button("Log Workout") and workout_name.strip():
      st.session_state.workouts.append({"name": workout_name.strip(), "duration": duration, "burned": burned})
      st.rerun()

  if st.session_state.workouts:
    st.markdown("### Today's Workouts")
    for idx, w in enumerate(st.session_state.workouts):
      col_a, col_b = st.columns([6, 1])
      col_a.write(f"- **{w['name']}**: {w['duration']} min | {w['burned']} kcal burned")
      if col_b.button("Remove", key=f"del_workout_{idx}"):
        st.session_state.workouts.pop(idx)
        st.rerun()

elif current_tab == "Steps":
  st.subheader("Steps Tracker")
  with st.form("steps_form"):
    steps_input = st.number_input("Today's Steps", min_value=0, value=st.session_state.steps, step=500)
    if st.form_submit_button("Update Steps"):
      st.session_state.steps = steps_input
      st.success(f"Updated Steps: {st.session_state.steps:,}")

elif current_tab == "Water":
  st.subheader("Water Intake")
  with st.form("water_form"):
    water_input = st.number_input("Water Consumed (Liters)", min_value=0.0, max_value=15.0, value=st.session_state.water, step=0.25)
    if st.form_submit_button("Update Water"):
      st.session_state.water = water_input
      st.success(f"Water Intake: {st.session_state.water} L")

elif current_tab == "Summary":
  st.subheader("Daily Summary")
  progress = min(total_eaten / st.session_state.target_calories, 1.0) if st.session_state.target_calories > 0 else 0.0
  st.progress(progress, text=f"Calorie Goal Progress: {int(progress * 100)}% ({total_eaten} / {st.session_state.target_calories} kcal)")

  c1, c2, c3, c4 = st.columns(4)
  c1.metric("Target Calories", f"{st.session_state.target_calories} kcal")
  c2.metric("Calories Eaten", f"{total_eaten} kcal")
  c3.metric("Calories Burned", f"{total_burned} kcal")
  c4.metric("Remaining", f"{remaining} kcal")

  c5, c6, c7 = st.columns(3)
  c5.metric("Total Protein", f"{total_protein} g")
  c6.metric("Steps", f"{st.session_state.steps:,}")
  c7.metric("Water", f"{st.session_state.water} L")

  if st.button("Reset Day"):
    st.session_state.meals = []
    st.session_state.workouts = []
    st.session_state.steps = 0
    st.session_state.water = 0.0
    st.rerun()
