import streamlit as st
import base64

st.set_page_config(page_title="Daily Fitness & Calorie Planner", layout="wide")


def set_hero_background(image_file):
  with open(image_file, "rb") as f:
    encoded_string = base64.b64encode(f.read()).decode()
  st.markdown(
      f"""
        <style>
        .stApp {{
            background-image: linear-gradient(rgba(10, 15, 20, 0.72), rgba(10, 15, 20, 0.82)), url("data:image/jpeg;base64,{encoded_string}");
            background-size: cover;
            background-position: center top;
            background-attachment: fixed;
            background-repeat: no-repeat;
        }}
        div[data-testid="stTabBar"] {{
            background: rgba(15, 23, 30, 0.65);
            backdrop-filter: blur(8px);
            -webkit-backdrop-filter: blur(8px);
            border-radius: 12px;
            padding: 6px 12px;
            border: 1px solid rgba(0, 255, 136, 0.20);
            margin-bottom: 20px;
        }}
        div[data-testid="stForm"], .stForm, .glass-card {{
            background: rgba(15, 25, 35, 0.60) !important;
            backdrop-filter: blur(12px) !important;
            -webkit-backdrop-filter: blur(12px) !important;
            border: 1px solid rgba(0, 255, 136, 0.25) !important;
            border-radius: 16px !important;
            padding: 25px !important;
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
            margin-bottom: 20px;
        }}
        div[data-testid="stFormSubmitButton"] button, .stButton>button {{
            background-color: #00ff88 !important;
            color: #0a0f14 !important;
            font-weight: bold !important;
            font-size: 16px !important;
            border-radius: 8px !important;
            border: none !important;
            padding: 10px 25px !important;
            transition: all 0.3s ease;
        }}
        div[data-testid="stFormSubmitButton"] button:hover, .stButton>button:hover {{
            background-color: #00cc6e !important;
            transform: scale(1.02);
            box-shadow: 0 0 15px rgba(0, 255, 136, 0.5);
        }}
        .header-bar {{
            text-align: center;
            color: #ffffff;
            font-size: 20px;
            font-weight: 700;
            letter-spacing: 1.5px;
            padding: 12px 0;
            border-bottom: 2px solid #00ff88;
            margin-bottom: 20px;
            background: rgba(10, 15, 20, 0.55);
            border-radius: 10px;
        }}
        </style>
        """,
      unsafe_allow_html=True,
  )


set_hero_background("banner.jpg")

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

st.markdown(
    '<div class="header-bar">DAILY FITNESS & CALORIE PLANNER - CRUSH YOUR'
    " GOALS TODAY</div>",
    unsafe_allow_html=True,
)

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(
    ["Goal", "Meals", "Workouts", "Steps", "Water", "Summary"]
)

with tab1:
  st.markdown(
      "<h2 style='color: white;'>Calculate Your Daily Needs</h2>",
      unsafe_allow_html=True,
  )
  with st.form("calc_form"):
    col1, col2 = st.columns(2)
    with col1:
      weight = st.number_input(
          "Weight (kg)", min_value=30, max_value=250, value=75
      )
      age = st.number_input("Age", min_value=10, max_value=100, value=20)
    with col2:
      height = st.number_input(
          "Height (cm)", min_value=100, max_value=250, value=180
      )
      gender = st.radio("Gender", ["Male", "Female"], horizontal=True)

    activity = st.selectbox(
        "Activity Level",
        [
            "Sedentary",
            "Lightly active",
            "Moderately active",
            "Very active",
            "Extra active",
        ],
        index=2,
    )
    goal = st.radio(
        "Goal",
        [
            "Maintain Weight",
            "Lose Weight (-500 kcal)",
            "Gain Muscle (+500 kcal)",
        ],
    )
    submitted = st.form_submit_button("Calculate Target")

  if submitted:
    if gender == "Male":
      bmr = 10 * weight + 6.25 * height - 5 * age + 5
    else:
      bmr = 10 * weight + 6.25 * height - 5 * age - 161

    activity_multipliers = {
        "Sedentary": 1.2,
        "Lightly active": 1.375,
        "Moderately active": 1.55,
        "Very active": 1.725,
        "Extra active": 1.9,
    }
    tdee = bmr * activity_multipliers[activity]

    if "Lose" in goal:
      st.session_state.target_calories = int(tdee - 500)
    elif "Gain" in goal:
      st.session_state.target_calories = int(tdee + 500)
    else:
      st.session_state.target_calories = int(tdee)

    st.success(f"Daily Target: {st.session_state.target_calories} kcal")

with tab2:
  st.markdown(
      "<h2 style='color: white;'>Log Your Meals</h2>", unsafe_allow_html=True
  )
  col_img1, col_img2 = st.columns(2)
  with col_img1:
    st.image("calories_card.jpg", use_container_width=True)
  with col_img2:
    st.image("protein_card.jpg", use_container_width=True)

  with st.form("meal_form"):
    c1, c2, c3 = st.columns(3)
    with c1:
      meal_name = st.text_input("Meal Name", placeholder="e.g. Chicken & Rice")
    with c2:
      meal_cals = st.number_input("Calories (kcal)", min_value=0, value=450)
    with c3:
      meal_protein = st.number_input("Protein (g)", min_value=0, value=35)
    add_meal = st.form_submit_button("Add Meal")

  if add_meal and meal_name:
    st.session_state.meals.append(
        {"name": meal_name, "calories": meal_cals, "protein": meal_protein}
    )
    st.success(f"Added: {meal_name}")

  if st.session_state.meals:
    st.write("### Today's Meals")
    for m in st.session_state.meals:
      st.write(f"- **{m['name']}**: {m['calories']} kcal | {m['protein']}g protein")

with tab3:
  st.markdown("<h2 style='color: white;'>Workouts</h2>", unsafe_allow_html=True)
  st.image("run_card.jpg", width=450)

  with st.form("workout_form"):
    c1, c2, c3 = st.columns(3)
    with c1:
      workout_name = st.text_input("Exercise", placeholder="e.g. Running")
    with c2:
      duration = st.number_input("Duration (min)", min_value=1, value=30)
    with c3:
      burned = st.number_input("Calories Burned", min_value=0, value=250)
    add_workout = st.form_submit_button("Log Workout")

  if add_workout and workout_name:
    st.session_state.workouts.append(
        {"name": workout_name, "duration": duration, "burned": burned}
    )
    st.success(f"Logged: {workout_name}")

  if st.session_state.workouts:
    st.write("### Today's Workouts")
    for w in st.session_state.workouts:
      st.write(f"- **{w['name']}**: {w['duration']} min | {w['burned']} kcal burned")

with tab4:
  st.markdown(
      "<h2 style='color: white;'>Steps Tracker</h2>", unsafe_allow_html=True
  )
  st.image("run_card.jpg", width=450)

  with st.form("steps_form"):
    steps_input = st.number_input(
        "Today's Steps", min_value=0, value=st.session_state.steps, step=500
    )
    save_steps = st.form_submit_button("Update Steps")
  if save_steps:
    st.session_state.steps = steps_input
    st.success(f"Updated Steps: {st.session_state.steps:,}")

with tab5:
  st.markdown(
      "<h2 style='color: white;'>Water Intake</h2>", unsafe_allow_html=True
  )
  st.image("water_card.jpg", width=450)

  with st.form("water_form"):
    water_input = st.number_input(
        "Water Consumed (Liters)",
        min_value=0.0,
        max_value=15.0,
        value=st.session_state.water,
        step=0.25,
    )
    save_water = st.form_submit_button("Update Water")
  if save_water:
    st.session_state.water = water_input
    st.success(f"Water Intake: {st.session_state.water} L")

with tab6:
  st.markdown(
      "<h2 style='color: white;'>Daily Summary</h2>", unsafe_allow_html=True
  )
  total_eaten = sum(m["calories"] for m in st.session_state.meals)
  total_protein = sum(m["protein"] for m in st.session_state.meals)
  total_burned = sum(w["burned"] for w in st.session_state.workouts)
  remaining = st.session_state.target_calories - total_eaten + total_burned

  c1, c2, c3, c4 = st.columns(4)
  c1.metric("Target Calories", f"{st.session_state.target_calories} kcal")
  c2.metric("Calories Eaten", f"{total_eaten} kcal")
  c3.metric("Calories Burned", f"{total_burned} kcal")
  c4.metric("Remaining", f"{remaining} kcal")

  c5, c6, c7 = st.columns(3)
  c5.metric("Total Protein", f"{total_protein} g")
  c6.metric("Steps", f"{st.session_state.steps:,}")
  c7.metric("Water", f"{st.session_state.water} L")
