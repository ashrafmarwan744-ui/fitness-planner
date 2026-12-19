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
    "AI Coach": ["summary_card.jpg", "assets/summary_card.jpg"],
    "Summary": ["summary_card.jpg", "assets/summary_card.jpg"],
}

defaults = {
    "show_dashboard": False,
    "active_tab": "Goal",
    "target_calories": 2500,
    "meals": [],
    "workouts": [],
    "steps": 0,
    "water": 0.0,
    "weight": 75,
    "goal_choice": "Maintain Weight",
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ===== FULL SCREEN BANNER =====
if not st.session_state.show_dashboard:
    banner_b64 = get_base64_image(find_asset(TAB_BACKGROUNDS["Goal"]))
    bg_css = (
        f"background-image: linear-gradient(rgba(8,7,17,0.25), rgba(8,7,17,0.85)), url('data:image/jpeg;base64,{banner_b64}');"
        if banner_b64
        else "background: linear-gradient(180deg, #080711 0%, #140e29 100%);"
    )
    st.markdown(f"""
        <style>
        #MainMenu, footer, header {{visibility: hidden;}}
        .stApp {{ {bg_css} background-size: cover; background-position: center; background-repeat: no-repeat; }}
        .block-container {{ min-height: 100vh; display: flex; flex-direction: column; justify-content: flex-end; align-items: center; padding-bottom: 50px; }}
        div.stButton > button {{ background: linear-gradient(90deg, #7828d9, #bd65ff); color: white; border: 1px solid #d5a4ff; border-radius: 14px; padding: 16px 40px; font-size: 18px; font-weight: bold; box-shadow: 0 0 30px rgba(135, 53, 255, 0.7); }}
        </style>
    """, unsafe_allow_html=True)

    _, center_col, _ = st.columns([1, 1.5, 1])
    with center_col:
        if st.button("START YOUR JOURNEY →", use_container_width=True):
            st.session_state.show_dashboard = True
            st.rerun()
    st.stop()

# ===== DASHBOARD HEADER & NAVIGATION =====
encoded_bg = get_base64_image(find_asset(TAB_BACKGROUNDS[st.session_state.active_tab]))
app_bg = (
    f"background-image: linear-gradient(135deg, rgba(9,8,22,0.88) 0%, rgba(18,12,38,0.82) 50%, rgba(9,8,22,0.92) 100%), url('data:image/jpeg;base64,{encoded_bg}');"
    if encoded_bg
    else "background: linear-gradient(180deg, #0b0a1a 0%, #120f26 100%);"
)

st.markdown(f"""
    <style>
    #MainMenu, footer, header {{visibility: hidden;}}
    .stApp {{ {app_bg} background-size: cover; background-position: center; background-attachment: fixed; }}
    div[data-testid="stMetric"] {{ background: rgba(22, 19, 46, 0.78); border: 1px solid rgba(168, 85, 247, 0.35); border-radius: 16px; padding: 16px; }}
    div[data-testid="stForm"] {{ background: rgba(20, 17, 42, 0.78); border: 1px solid rgba(168, 85, 247, 0.30); border-radius: 16px; padding: 20px; }}
    div[data-testid="stFormSubmitButton"] button, .stButton > button {{ background: linear-gradient(90deg, #7c3aed 0%, #a855f7 60%, #d946ef 100%); color: white; font-weight: bold; border: none; border-radius: 10px; }}
    </style>
""", unsafe_allow_html=True)

total_eaten = sum(m["calories"] for m in st.session_state.meals)
total_protein = sum(m["protein"] for m in st.session_state.meals)
total_burned = sum(w["burned"] for w in st.session_state.workouts)
remaining = st.session_state.target_calories - total_eaten + total_burned

head_col1, head_col2 = st.columns([5, 1])
with head_col1:
    st.title("Daily Fitness & Calorie Planner")
    st.caption("Personal Health, Nutrition & Workout Dashboard")
with head_col2:
    st.write("")
    if st.button("← Home", use_container_width=True):
        st.session_state.show_dashboard = False
        st.rerun()

k1, k2, k3, k4 = st.columns(4)
k1.metric("Calories Today", f"{total_eaten:,} kcal", f"Goal: {st.session_state.target_calories:,} kcal")
k2.metric("Current Weight", f"{st.session_state.weight} kg", "Biometric baseline")
k3.metric("Workouts Logged", f"{len(st.session_state.workouts)}", f"{total_burned:,} kcal burned")
k4.metric("Remaining Balance", f"{remaining:,} kcal", f"Protein: {total_protein} g")

st.divider()

nav_cols = st.columns(7)
for i, tab_name in enumerate(TAB_BACKGROUNDS.keys()):
    label = f"● {tab_name}" if st.session_state.active_tab == tab_name else tab_name
    if nav_cols[i].button(label, key=f"nav_{tab_name}", use_container_width=True):
        st.session_state.active_tab = tab_name
        st.rerun()

st.write("")
current_tab = st.session_state.active_tab
if current_tab == "Goal":
    st.subheader("Goal Calculator")
    with st.form("calc_form"):
        col1, col2 = st.columns(2)
        weight = col1.number_input("Weight (kg)", min_value=30, max_value=250, value=st.session_state.weight)
        age = col1.number_input("Age", min_value=10, max_value=100, value=20)
        height = col2.number_input("Height (cm)", min_value=100, max_value=250, value=180)
        gender = col2.radio("Gender", ["Male", "Female"], horizontal=True)
        activity = st.selectbox("Activity Level", ["Sedentary", "Lightly active", "Moderately active", "Very active", "Extra active"], index=2)
        goal = st.radio("Goal", ["Maintain Weight", "Lose Weight (-500 kcal)", "Gain Muscle (+500 kcal)"])
        if st.form_submit_button("Calculate Target"):
            st.session_state.weight = weight
            st.session_state.goal_choice = goal
            bmr = (10 * weight + 6.25 * height - 5 * age + 5) if gender == "Male" else (10 * weight + 6.25 * height - 5 * age - 161)
            multipliers = {"Sedentary": 1.2, "Lightly active": 1.375, "Moderately active": 1.55, "Very active": 1.725, "Extra active": 1.9}
            tdee = bmr * multipliers[activity]
            st.session_state.target_calories = int(tdee - 500) if "Lose" in goal else int(tdee + 500) if "Gain" in goal else int(tdee)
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
                st.session_state.meals.append({"name": meal_name.strip(), "calories": meal_cals, "protein": meal_protein})
                st.rerun()
        if st.session_state.meals:
            st.subheader("Today's Meals")
            for idx, m in enumerate(st.session_state.meals):
                col_a, col_b = st.columns([5, 1])
                col_a.write(f"- **{m['name']}**: {m['calories']} kcal | {m['protein']}g protein")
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
                st.session_state.workouts.append({"name": workout_name.strip(), "duration": duration, "burned": burned})
                st.rerun()
        if st.session_state.workouts:
            st.subheader("Today's Workouts")
            for idx, w in enumerate(st.session_state.workouts):
                col_a, col_b = st.columns([5, 1])
                col_a.write(f"- **{w['name']}**: {w['duration']} min | {w['burned']} kcal burned")
                if col_b.button("Remove", key=f"del_workout_{idx}"):
                    st.session_state.workouts.pop(idx)
                    st.rerun()

elif current_tab == "Steps":
    left, right = st.columns([1, 1.5])
    with left:
        card_path = find_asset(TAB_BACKGROUNDS["Steps"])
        if card_path:
            st.image(card_path, use_container_width=True)
    with right:
        st.subheader("Steps Tracker")
        distance_km = round(st.session_state.steps * 0.00075, 2)
        s1, s2 = st.columns(2)
        s1.metric("Steps Taken", f"{st.session_state.steps:,}", "Goal: 10,000 steps")
        s2.metric("Estimated Distance", f"{distance_km} km", f"{int(st.session_state.steps * 0.04)} kcal burned")
        with st.form("steps_form"):
            steps_input = st.number_input("Enter Today's Steps", min_value=0, value=st.session_state.steps, step=500)
            if st.form_submit_button("Update Steps"):
                st.session_state.steps = steps_input
                st.rerun()

elif current_tab == "Water":
    left, right = st.columns([1, 1.5])
    with left:
        card_path = find_asset(TAB_BACKGROUNDS["Water"])
        if card_path:
            st.image(card_path, use_container_width=True)
    with right:
        st.subheader("Water Intake")
        hydration_pct = min(int((st.session_state.water / 3.0) * 100), 100)
        w1, w2 = st.columns(2)
        w1.metric("Water Consumed", f"{st.session_state.water} L", "Goal: 3.0 L")
        w2.metric("Hydration Progress", f"{hydration_pct}%", f"Remaining: {max(round(3.0 - st.session_state.water, 2), 0)} L")
        with st.form("water_form"):
            water_input = st.number_input("Water Consumed (Liters)", min_value=0.0, max_value=15.0, value=st.session_state.water, step=0.25)
            if st.form_submit_button("Update Water"):
                st.session_state.water = water_input
                st.rerun()

elif current_tab == "AI Coach":
    st.subheader("AI Fitness & Nutrition Coach")
    st.caption("Smart Macro Targets, Meal Split & Workout Plan tailored to your body metrics")

    default_idx = 1 if "Lose" in st.session_state.goal_choice else 2 if "Gain" in st.session_state.goal_choice else 0
    goal_type = st.selectbox("Select Your Fitness Goal", ["Maintain & Tone", "Lose Weight (Fat Loss)", "Gain Muscle (Hypertrophy)"], index=default_idx)

    w = st.session_state.weight
    cals = st.session_state.target_calories
    protein_g = int(w * 2.1) if "Lose" in goal_type else int(w * 2.0) if "Gain" in goal_type else int(w * 1.6)
    fats_g = int((cals * 0.25) / 9) if ("Lose" in goal_type or "Gain" in goal_type) else int((cals * 0.28) / 9)
    carbs_g = int(max(cals - (protein_g * 4) - (fats_g * 9), 50) / 4)

    st.markdown("### 1. Daily Recommended Macros")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Daily Calories", f"{cals:,} kcal")
    m2.metric("Protein", f"{protein_g} g", f"{protein_g * 4} kcal")
    m3.metric("Carbohydrates", f"{carbs_g} g", f"{carbs_g * 4} kcal")
    m4.metric("Healthy Fats", f"{fats_g} g", f"{fats_g * 9} kcal")

    st.divider()
    col_p1, col_p2 = st.columns(2)
    with col_p1:
        st.markdown("### 2. Recommended Workout Plan")
        if "Lose" in goal_type:
            st.info(
                "**Fat Loss & Conditioning Split**\n\n"
                "- **Day 1:** Upper Body Weights (45 min) + 20 min Incline Walk\n"
                "- **Day 2:** HIIT Cardio & Core (35 min)\n"
                "- **Day 3:** Lower Body Weights (45 min) + 15 min Cycling\n"
                "- **Day 4:** Active Recovery (10,000 Steps)\n"
                "- **Day 5:** Full Body Circuit (40 min)"
            )
        elif "Gain" in goal_type:
            st.info(
                "**Muscle Hypertrophy (Push / Pull / Legs)**\n\n"
                "- **Day 1:** Push (Chest, Shoulders, Triceps) — 4x8-12 reps\n"
                "- **Day 2:** Pull (Back, Biceps, Rear Delts) — 4x8-12 reps\n"
                "- **Day 3:** Legs & Abs (Squats, Lunges, Calves) — 4x8-12 reps\n"
                "- **Day 4:** Rest & Recovery\n"
                "- **Day 5:** Upper / Lower Compound Strength"
            )
        else:
            st.info(
                "**Balanced Strength & Endurance**\n\n"
                "- **Day 1:** Full Body Resistance Training (45 min)\n"
                "- **Day 2:** Moderate Running / Cardio (30 min)\n"
                "- **Day 3:** Upper Body & Core (45 min)\n"
                "- **Day 4:** Lower Body & Mobility (45 min)"
            )

    with col_p2:
        st.markdown("### 3. Smart Meal Distribution")
        st.success(
            f"**Daily Target: {protein_g}g Protein | {carbs_g}g Carbs | {fats_g}g Fats**\n\n"
            f"- **Breakfast:** Eggs or Greek Yogurt + Oats (~{int(protein_g*0.25)}g P, {int(carbs_g*0.30)}g C)\n"
            f"- **Lunch:** Chicken Breast / Lean Beef + Rice (~{int(protein_g*0.40)}g P, {int(carbs_g*0.45)}g C)\n"
            f"- **Pre/Post Workout:** Whey Shake or Banana + Nuts (~{int(protein_g*0.15)}g P, {int(carbs_g*0.15)}g C)\n"
            f"- **Dinner:** Tuna / Cottage Cheese + Salad & Olive Oil (~{int(protein_g*0.20)}g P, {int(carbs_g*0.10)}g C)"
        )

elif current_tab == "Summary":
    left, right = st.columns([1, 1.5])
    with left:
        card_path = find_asset(TAB_BACKGROUNDS["Summary"])
        if card_path:
            st.image(card_path, use_container_width=True)
    with right:
        st.subheader("Daily Summary")
        progress = min(total_eaten / st.session_state.target_calories, 1.0) if st.session_state.target_calories > 0 else 0.0
        st.progress(progress, text=f"Calorie Goal Progress: {int(progress * 100)}% ({total_eaten} / {st.session_state.target_calories} kcal)")
        c1, c2 = st.columns(2)
        c1.metric("Target Calories", f"{st.session_state.target_calories} kcal")
        c2.metric("Calories Eaten", f"{total_eaten} kcal")
        c3, c4 = st.columns(2)
        c3.metric("Calories Burned", f"{total_burned} kcal")
        c4.metric("Remaining Balance", f"{remaining} kcal")
        c5, c6, c7 = st.columns(3)
