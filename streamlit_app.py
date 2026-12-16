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
            background-image: linear-gradient(rgba(10, 15, 20, 0.65), rgba(10, 15, 20, 0.75)), url("data:image/jpeg;base64,{encoded_string}");
            background-size: cover;
            background-position: center top;
            background-attachment: fixed;
            background-repeat: no-repeat;
        }}
        div[data-testid="stTabBar"] {{
            background: rgba(15, 23, 30, 0.60);
            backdrop-filter: blur(8px);
            -webkit-backdrop-filter: blur(8px);
            border-radius: 12px;
            padding: 6px 12px;
            border: 1px solid rgba(0, 255, 136, 0.15);
            margin-bottom: 20px;
        }}
        div[data-testid="stForm"], .stForm {{
            background: rgba(15, 25, 35, 0.55) !important;
            backdrop-filter: blur(12px) !important;
            -webkit-backdrop-filter: blur(12px) !important;
            border: 1px solid rgba(0, 255, 136, 0.25) !important;
            border-radius: 16px !important;
            padding: 25px !important;
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        }}
        div[data-testid="stFormSubmitButton"] button {{
            background-color: #00ff88 !important;
            color: #0a0f14 !important;
            font-weight: bold !important;
            font-size: 16px !important;
            border-radius: 8px !important;
            border: none !important;
            padding: 10px 25px !important;
            transition: all 0.3s ease;
        }}
        div[data-testid="stFormSubmitButton"] button:hover {{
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
            background: rgba(10, 15, 20, 0.45);
            border-radius: 10px;
        }}
        </style>
        """,
      unsafe_allow_html=True,
  )


set_hero_background("banner.jpg")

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
      target_calories = int(tdee - 500)
    elif "Gain" in goal:
      target_calories = int(tdee + 500)
    else:
      target_calories = int(tdee)

    st.success(f"Daily Target: {target_calories} kcal")

with tab2:
  st.markdown(
      "<h2 style='color: white;'>Log Your Meals</h2>", unsafe_allow_html=True
  )

with tab3:
  st.markdown("<h2 style='color: white;'>Workouts</h2>", unsafe_allow_html=True)

with tab4:
  st.markdown(
      "<h2 style='color: white;'>Steps Tracker</h2>", unsafe_allow_html=True
  )

with tab5:
  st.markdown(
      "<h2 style='color: white;'>Water Intake</h2>", unsafe_allow_html=True
  )

with tab6:
  st.markdown(
      "<h2 style='color: white;'>Daily Summary</h2>", unsafe_allow_html=True
  )
