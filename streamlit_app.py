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

if "show_dashboard" not in st.session_state:
  st.session_state.show_dashboard = False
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

# ===== FULL SCREEN BANNER (PURE PYTHON COMPONENTS) =====
if not st.session_state.show_dashboard:
  banner_path = find_asset(TAB_BACKGROUNDS["Goal"])
  banner_b64 = get_base64_image(banner_path)

  if banner_b64:
    bg_css = (
        "background-image: linear-gradient(rgba(8, 7, 17, 0.25), rgba(8, 7, 17,"
        f" 0.85)), url('data:image/jpeg;base64,{banner_b64}');"
    )
  else:
    bg_css = "background: linear-gradient(180deg, #080711 0%, #140e29 100%);"

  st.markdown(
      f"""
        <style>
        #MainMenu, footer, header {{visibility: hidden;}}
        .stApp {{
            {bg_css}
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        }}
        .block-container {{
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            justify-content: flex-end;
            align-items: center;
            padding-bottom: 50px;
        }}
        div.stButton > button {{
            background: linear-gradient(90deg, #7828d9, #bd65ff);
            color: white;
            border: 1px solid #d5a4ff;
            border-radius: 14px;
            padding: 16px 40px;
            font-size: 18px;
            font-weight: bold;
            box-shadow: 0 0 30px rgba(135, 53, 255, 0.7);
        }}
        </style>
    """,
      unsafe_allow_html=True,
  )

  _, center_col, _ = st.columns([1, 1.5, 1])
  with center_col:
    if st.button("START YOUR JOURNEY →", use_container_width=True):
      st.session_state.show_dashboard = True
      st.rerun()

  st.stop()

# ===== DASHBOARD (PURE PYTHON COMPONENTS) =====
bg_path = find_asset(TAB_BACKGROUNDS[st.session_state.active_tab])
encoded_bg = get_base64_image(bg_path)

if encoded_bg:
  app_bg = (
      "background-image: linear-gradient(135deg, rgba(9, 8, 22, 0.88) 0%,"
      " rgba(18, 12, 38, 0.82) 50%, rgba(9, 8, 22, 0.92) 100%),"
      f" url('data:image/jpeg;base64,{encoded_bg}');"
  )
else:
  app_bg = "background: linear-gradient(180deg, #0b0a1a 0%, #120f26 100%);"

st.markdown(
    f"""
    <style>
    #MainMenu, footer, header {{visibility: hidden;}}
    .stApp {{
        {app_bg}
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}
    div[data-testid="stMetric"] {{
        background: rgba(22, 19, 46, 0.78);
        border: 1px solid rgba(168, 85, 247, 0.35);
        border-radius: 16px;
        padding: 16px;
    }}
    div[data-testid="stForm"] {{
        background: rgba(20, 17, 42, 0.78);
        border: 1px solid rgba(168, 85, 247, 0.30);
        border-radius: 16px;
        padding: 20px;
    }}
    div[data-testid="stFormSubmitButton"] button, .stButton > button {{
        background: linear-gradient(90deg, #7c3aed 0%, #a855f7 60%, #d946ef 100%);
        color: white;
        font-weight: bold;
        border: none;
        border-radius: 10px;
    }}
    </style>
""",
    unsafe_allow_html=True,
)

total_eaten = sum(m["calories"] for m in st.session_state.meals)
total_protein = sum(m["protein"] for m in st.session_state.meals)
total_burned = sum(w["burned"] for w in st.session_state.workouts)
remaining = st.session_state.target_calories - total_eaten + total_burned

head_col1, head_col2 = st.columns([5, 1])
with head_col1:
  st.title("Daily Fitness & Calorie Planner")
  st.caption("Personal Health, Nutrition & Workout Dashboard")
with head_col2:
  st.markdown("<br>", unsafe_allow_html=True)
  if st.button("← Home", use_container_width=True):
    st.session_state.show_dashboard = False
    st.rerun()

k1, k2, k3, k4 = st.columns(4)
k1.metric(
    "Calories Today",
    f"{total_eaten:,} kcal",
    f"Goal: {st.session_state.target_calories:,} kcal",
)
k2.metric(
    "Current Weight", f"{st.session_state.weight} kg", "Biometric baseline"
)
k3.metric(
    "Workouts Logged",
    f"{len(st.session_state.workouts)}",
    f"{total_burned:,} kcal burned",
)
k4.metric(
    "Remaining Balance", f"{remaining:,} kcal", f"Protein: {total_protein} g"
)

st.divider()

nav_cols = st.columns(6)
for i, tab_name in enumerate(TAB_BACKGROUNDS.keys()):
  label = (
      f"● {tab_name}" if st.session_state.active_tab == tab_name else tab_name
  )
  if nav_cols[i].button(label, key=f"nav_{tab_name}", use_container_width=True):
    st.session_state.active_tab = tab_name
    st.rerun()

st.markdown("<br>", unsafe_allow_html=True)
current_tab = st.session_state.active_tab

if current_tab == "Goal":
  st.subheader("Goal Calculator")
  with st.form("calc_form"):
    col1, col2 = st.columns(2)
    with col1:
      weight = st.number_input(
          "Weight (kg)",
          min_value=30,
          max_value=250,
          value=st.session_state.weight,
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
    if st.form_submit_button("Calculate Target"):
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
      st.session_state.target_calories = (
          int(tdee - 500)
          if "Lose" in goal
          else int(tdee + 500) if "Gain" in goal else int(tdee)
      )
      st.success(f"Daily Target updated: {st.session_state.target_calories} kcal")

elif current_tab == "Meals":
  left, right = st.columns([1, 1.5])
  with left:
    card_path = find_asset(TAB_BACKGROUNDS["Meals"])
    if card_path:
      st.image(card_path, use_container_width=True)
  with right:
    st.subheader("Log Your Meals")
    with st.form("meal_form"):
      c1, c2, c3 = st.columns(3)
      meal_name = c1.text_input("Meal Name", placeholder="e.g. Chicken & Rice")
      meal_cals = c2.number_input("Calories (kcal)", min_value=0, value=450)
      meal_protein = c3.number_input("Protein (g)", min_value=0, value=35)
      if st.form_submit_button("Add Meal") and meal_name.strip():
        st.session_state.meals.append({
            "name": meal_name.strip(),
            "calories": meal_cals,
            "protein": meal_protein,
        })
        st.rerun()

    if st.session_state.meals:
      st.subheader("Today's Meals")
      for idx, m in enumerate(st.session_state.meals):
        col_a, col_b = st.columns([5, 1])
        col_a.write(
            f"- **{m['name']}**: {m['calories']} kcal | {m['protein']}g protein"
        )
        if col_b.button("Remove", key=f"del_meal_{idx}"):
          st.session_state.meals.pop(idx)
          st.rerun()

elif current_tab == "Workouts":
  left, right = st.columns([1, 1.5])
  with left:
    card_path = find_asset(TAB_BACKGROUNDS["Workouts"])
    if card_path:
      st.image(card_path, use_container_width=True)
  with right:
    st.subheader("Workouts & Training")
    with st.form("workout_form"):
      c1, c2, c3 = st.columns(3)
      workout_name = c1.text_input("Exercise", placeholder="e.g. Running")
      duration = c2.number_input("Duration (min)", min_value=1, value=30)
      burned = c3.number_input("Calories Burned", min_value=0, value=250)
      if st.form_submit_button("Log Workout") and workout_name.strip():
        st.session_state.workouts.append({
            "name": workout_name.strip(),
            "duration": duration,
            "burned": burned,
        })
        st.rerun()

    if st.session_state.workouts:
      st.subheader("Today's Workouts")
      for idx, w in enumerate(st.session_state.workouts):
        col_a, col_b = st.columns([5, 1])
        col_a.write(
            f"- **{w['name']}**: {w['duration']} min | {w['burned']} kcal"
            " burned"
        )
