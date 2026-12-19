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


def inject_theme_css():
  st.markdown(
      """
        <style>
        /* Clean dark gradient background — no banner image behind every page */
        .stApp {
            background:
                radial-gradient(circle at 15% 15%, rgba(124, 58, 237, 0.22), transparent 45%),
                radial-gradient(circle at 85% 20%, rgba(217, 70, 239, 0.14), transparent 40%),
                linear-gradient(180deg, #0b0a1a 0%, #120f26 100%);
            background-attachment: fixed;
            color: #f3f4f6;
        }
        .block-container {
            padding-top: 1.4rem;
            padding-bottom: 3rem;
            max-width: 1280px;
        }
        .dash-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 16px;
            background: rgba(24, 21, 48, 0.78);
            backdrop-filter: blur(14px);
            -webkit-backdrop-filter: blur(14px);
            border: 1px solid rgba(168, 85, 247, 0.30);
            border-radius: 18px;
            padding: 18px 24px;
            margin-bottom: 18px;
            box-shadow: 0 12px 32px rgba(0, 0, 0, 0.38);
        }
        .dash-title {
            font-size: 30px;
            font-weight: 800;
            margin: 0;
            color: #ffffff;
        }
        .dash-subtitle {
            font-size: 14px;
            color: #b4b2d1;
            margin: 4px 0 0 0;
        }
        .badge-pill {
            background: linear-gradient(90deg, #7c3aed, #c026d3);
            color: #ffffff;
            padding: 8px 16px;
            border-radius: 999px;
            font-size: 13px;
            font-weight: 700;
            white-space: nowrap;
        }
        div[data-testid="stTabBar"] {
            background: rgba(22, 19, 44, 0.80);
            backdrop-filter: blur(12px);
            border-radius: 14px;
            padding: 6px;
            border: 1px solid rgba(168, 85, 247, 0.25);
            margin-bottom: 20px;
        }
        button[data-baseweb="tab"] {
            border-radius: 10px !important;
            color: #c4c2dc !important;
            font-weight: 600 !important;
        }
        button[data-baseweb="tab"][aria-selected="true"] {
            background: linear-gradient(90deg, #7c3aed, #a855f7) !important;
            color: #ffffff !important;
        }
        .kpi-card {
            background: rgba(26, 23, 52, 0.78);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(168, 85, 247, 0.26);
            border-radius: 16px;
            padding: 18px 20px;
            margin-bottom: 14px;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.30);
        }
        .kpi-label {
            font-size: 13px;
            color: #a5a3c2;
            margin-bottom: 6px;
        }
        .kpi-value {
            font-size: 28px;
            font-weight: 800;
            color: #ffffff;
            margin: 0;
        }
        .kpi-sub {
            font-size: 12px;
            color: #c084fc;
            margin-top: 6px;
        }
        /* Background image banner behind section text */
        .section-bg-banner {
            position: relative;
            border-radius: 18px;
            overflow: hidden;
            border: 1px solid rgba(168, 85, 247, 0.35);
            margin-bottom: 18px;
            padding: 40px 28px;
            background-size: cover;
            background-position: center;
            box-shadow: 0 10px 28px rgba(0, 0, 0, 0.38);
        }
        .section-bg-banner h2 {
            margin: 0 0 8px 0;
            font-size: 30px;
            font-weight: 800;
            color: #ffffff;
            text-shadow: 0 2px 12px rgba(0, 0, 0, 0.65);
        }
        .section-bg-banner p {
            margin: 0;
            font-size: 15px;
            color: #e5e7eb;
            max-width: 680px;
            text-shadow: 0 1px 8px rgba(0, 0, 0, 0.65);
        }
        div[data-testid="stForm"], .stForm {
            background: rgba(24, 21, 48, 0.76) !important;
            backdrop-filter: blur(14px) !important;
            border: 1px solid rgba(168, 85, 247, 0.28) !important;
            border-radius: 16px !important;
            padding: 22px !important;
        }
        div[data-testid="stFormSubmitButton"] button, .stButton > button {
            background: linear-gradient(90deg, #7c3aed 0%, #a855f7 60%, #d946ef 100%) !important;
            color: #ffffff !important;
            font-weight: 700 !important;
            border: none !important;
            border-radius: 10px !important;
            padding: 10px 22px !important;
        }
        </style>
        """,
      unsafe_allow_html=True,
  )


def render_bg_header(title, subtitle, image_candidates):
  path = find_asset(image_candidates)
  encoded = get_base64_image(path)
  if encoded:
    bg_style = (
        f"background-image: linear-gradient(90deg, rgba(11, 10, 26, 0.88) 0%, rgba(18, 14, 40, 0.55) 100%), "
        f'url("data:image/jpeg;base64,{encoded}");'
    )
  else:
    bg_style = (
        "background: linear-gradient(135deg, rgba(124, 58, 237, 0.35), rgba(24, 21, 48, 0.90));"
    )

  st.markdown(
      f"""
        <div class="section-bg-banner" style='{bg_style}'>
            <h2>{title}</h2>
            <p>{subtitle}</p>
        </div>
        """,
      unsafe_allow_html=True,
  )


inject_theme_css()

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

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(
    ["Goal", "Meals", "Workouts", "Steps", "Water", "Summary"]
)

with tab1:
  render_bg_header(
      "Goal Calculator",
      "Calculate your daily BMR, TDEE, and personalized calorie target.",
      ["banner.jpg", "assets/banner.jpg"],
  )
  with st.form("calc_form"):
    col1, col2 = st.columns(2)
    with col1:
      weight = st.number_input(
          "Weight (kg)", min_value=30, max_value=250, value=st.session_state.weight
      )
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
    submitted = st.form_submit_button("Calculate Target")

  if submitted:
    st.session_state.weight = weight
    bmr = (
        (10 * weight + 6.25 * height - 5 * age + 5)
        if gender == "Male"
        else (10 * weight + 6.25 * height - 5 * age - 161)
    )
    multipliers = {
        "Sedentary": 1.2,
        "Lightly active": 1.375,
        "Moderately active": 1.55,
        "Very active": 1.725,
        "Extra active": 1.9,
    }
    tdee = bmr * multipliers[activity]
    if "Lose" in goal:
      st.session_state.target_calories = int(tdee - 500)
    elif "Gain" in goal:
      st.session_state.target_calories = int(tdee + 500)
    else:
      st.session_state.target_calories = int(tdee)
    st.success(f"Daily Target updated: {st.session_state.target_calories} kcal")

with tab2:
  # صورة الوجبات موجودة ورا الكلام مباشرة
  render_bg_header(
      "Log Your Meals",
      "Track your daily calories, protein intake, and meals in real time.",
      ["calories_card.jpg", "assets/calories_card.jpg"],
  )
  with st.form("meal_form"):
    c1, c2, c3 = st.columns(3)
    with c1:
      meal_name = st.text_input("Meal Name", placeholder="e.g. Chicken & Rice")
    with c2:
      meal_cals = st.number_input("Calories (kcal)", min_value=0, value=450)
    with c3:
      meal_protein = st.number_input("Protein (g)", min_value=0, value=35)
    add_meal = st.form_submit_button("Add Meal")

  if add_meal and meal_name.strip():
    st.session_state.meals.append(
        {"name": meal_name.strip(), "calories": meal_cals, "protein": meal_protein}
    )
    st.rerun()

  if st.session_state.meals:
    st.markdown("### Today's Meals")
    for idx, m in enumerate(st.session_state.meals):
      col_a, col_b = st.columns([5, 1])
      col_a.write(
          f"- **{m['name']}**: {m['calories']} kcal | {m['protein']}g protein"
      )
      if col_b.button("Remove", key=f"del_meal_{idx}"):
        st.session_state.meals.pop(idx)
        st.rerun()

with tab3:
  render_bg_header(
      "Workouts & Training",
      "Log your exercises, duration, and total calories burned.",
      ["run_card.jpg", "assets/run_card.jpg"],
  )
  with st.form("workout_form"):
    c1, c2, c3 = st.columns(3)
    with c1:
      workout_name = st.text_input("Exercise", placeholder="e.g. Running")
    with c2:
      duration = st.number_input("Duration (min)", min_value=1, value=30)
    with c3:
      burned = st.number_input("Calories Burned", min_value=0, value=250)
    add_workout = st.form_submit_button("Log Workout")

  if add_workout and workout_name.strip():
    st.session_state.workouts.append(
        {"name": workout_name.strip(), "duration": duration, "burned": burned}
    )
    st.rerun()

  if st.session_state.workouts:
    st.markdown("### Today's Workouts")
    for idx, w in enumerate(st.session_state.workouts):
      col_a, col_b = st.columns([5, 1])
      col_a.write(
          f"- **{w['name']}**: {w['duration']} min | {w['burned']} kcal burned"
      )
      if col_b.button("Remove", key=f"del_workout_{idx}"):
        st.session_state.workouts.pop(idx)
        st.rerun()

with tab4:
  render_bg_header(
      "Steps Tracker",
      "Monitor your daily walking goal and stay active.",
      ["steps_card.jpg", "assets/steps_card.jpg"],
  )
  with st.form("steps_form"):
    steps_input = st.number_input(
        "Today's Steps", min_value=0, value=st.session_state.steps, step=500
    )
    if st.form_submit_button("Update Steps"):
      st.session_state.steps = steps_input
      st.success(f"Updated Steps: {st.session_state.steps:,}")

with tab5:
  render_bg_header(
      "Water Intake",
      "Track your daily hydration in liters.",
      ["water_card.jpg", "assets/water_card.jpg"],
  )
  with st.form("water_form"):
    water_input = st.number_input(
        "Water Consumed (Liters)",
        min_value=0.0,
        max_value=15.0,
        value=st.session_state.water,
        step=0.25,
    )
    if st.form_submit_button("Update Water"):
      st.session_state.water = water_input
      st.success(f"Water Intake: {st.session_state.water} L")

with tab6:
  render_bg_header(
      "Daily Summary",
      "Your complete calorie balance, protein, steps, and hydration overview.",
      ["summary_card.jpg", "assets/summary_card.jpg"],
  )
  progress = (
      min(total_eaten / st.session_state.target_calories, 1.0)
      if st.session_state.target_calories > 0
      else 0.0
  )
  st.progress(
      progress,
      text=f"Calorie Goal Progress: {int(progress * 100)}% ({total_eaten} / {st.session_state.target_calories} kcal)",
  )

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
