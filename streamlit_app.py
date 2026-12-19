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
total_carbs = sum(m.get("carbs", 0) for m in st.session_state.meals)
total_fats = sum(m.get("fats", 0) for m in st.session_state.meals)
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
k4.metric("Remaining Balance", f"{remaining:,} kcal", f"P: {total_protein}g • C: {total_carbs}g • F: {total_fats}g")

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
        st.subheader("Smart Meal Suggestions & Logger")
        SUGGESTED_MEALS = {
            "4 Eggs + 80g Oats + 1 Banana (Breakfast)": {"cals": 560, "p": 32, "c": 68, "f": 18},
            "250g Cottage Cheese (Quraish) + 2 Toast + Olive Oil": {"cals": 420, "p": 34, "c": 32, "f": 16},
            "200g Grilled Chicken Breast + 150g Cooked Rice": {"cals": 520, "p": 48, "c": 58, "f": 8},
            "200g Lean Minced Beef + 200g Baked Potatoes": {"cals": 580, "p": 44, "c": 46, "f": 22},
            "1 Can Tuna (Drained) + Green Salad + 1 Baladi Bread": {"cals": 390, "p": 32, "c": 45, "f": 6},
            "200g Grilled Tilapia Fish + 150g Rice + Salad": {"cals": 460, "p": 42, "c": 55, "f": 6},
            "1 Scoop Whey Protein + 250ml Milk + 30g Peanut Butter": {"cals": 450, "p": 38, "c": 24, "f": 21},
            "Greek Yogurt (200g) + 30g Almonds + Honey": {"cals": 360, "p": 22, "c": 26, "f": 18},
        }
        with st.expander("🍽️ Quick Add from Suggested Healthy Meals", expanded=True):
            selected_meal = st.selectbox("Choose a suggested meal:", list(SUGGESTED_MEALS.keys()))
            info = SUGGESTED_MEALS[selected_meal]
            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Calories", f"{info['cals']} kcal")
            m2.metric("Protein", f"{info['p']} g")
            m3.metric("Carbs", f"{info['c']} g")
            m4.metric("Fats", f"{info['f']} g")
            if st.button("➕ Log This Suggested Meal", use_container_width=True):
                st.session_state.meals.append({
                    "name": selected_meal.split(" (")[0],
                    "calories": info["cals"],
                    "protein": info["p"],
                    "carbs": info["c"],
                    "fats": info["f"],
                })
                st.rerun()

        st.markdown("#### Or Log a Custom Meal")
        with st.form("meal_form"):
            meal_name = st.text_input("Meal Name", placeholder="e.g. Custom Meal")
            c1, c2, c3, c4 = st.columns(4)
            meal_cals = c1.number_input("Calories (kcal)", min_value=0, value=450)
            meal_protein = c2.number_input("Protein (g)", min_value=0, value=35)
            meal_carbs = c3.number_input("Carbs (g)", min_value=0, value=50)
            meal_fats = c4.number_input("Fats (g)", min_value=0, value=10)
            if st.form_submit_button("Add Custom Meal") and meal_name.strip():
                st.session_state.meals.append({
                    "name": meal_name.strip(),
                    "calories": meal_cals,
                    "protein": meal_protein,
                    "carbs": meal_carbs,
                    "fats": meal_fats,
                })
                st.rerun()

        if st.session_state.meals:
            st.subheader("Today's Logged Meals")
            for idx, m in enumerate(st.session_state.meals):
                col_a, col_b = st.columns([5, 1])
                col_a.write(
                    f"- **{m['name']}**: {m['calories']} kcal | "
                    f"P: {m['protein']}g • C: {m.get('carbs', 0)}g • F: {m.get('fats', 0)}g"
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
    st.caption("Smart Macro Targets, Interactive Workout Splits & Meal Distribution")

    col_sel1, col_sel2 = st.columns(2)
    with col_sel1:
        default_idx = 1 if "Lose" in st.session_state.goal_choice else 2 if "Gain" in st.session_state.goal_choice else 0
        goal_type = st.selectbox(
            "1. Select Your Fitness Goal",
            ["Maintain & Tone", "Lose Weight (Fat Loss)", "Gain Muscle (Hypertrophy)"],
            index=default_idx,
        )
    with col_sel2:
        workout_style = st.selectbox(
            "2. Choose Your Preferred Workout System",
            [
                "Push / Pull / Legs (PPL - 6 Days)",
                "Upper / Lower Split (4 Days)",
                "Full Body Workout (3 Days)",
                "Bro Split - Single Muscle/Day (5 Days)",
                "Home Workout - No Equipment (4 Days)",
                "HIIT & Fat Burn Cardio (5 Days)",
            ],
        )

    w = st.session_state.weight
    cals = st.session_state.target_calories
    protein_g = int(w * 2.1) if "Lose" in goal_type else int(w * 2.0) if "Gain" in goal_type else int(w * 1.6)
    fats_g = int((cals * 0.25) / 9) if ("Lose" in goal_type or "Gain" in goal_type) else int((cals * 0.28) / 9)
    carbs_g = int(max(cals - (protein_g * 4) - (fats_g * 9), 50) / 4)

    st.markdown("### Daily Recommended Macros")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Daily Calories", f"{cals:,} kcal")
    m2.metric("Protein", f"{protein_g} g", f"{protein_g * 4} kcal")
    m3.metric("Carbohydrates", f"{carbs_g} g", f"{carbs_g * 4} kcal")
    m4.metric("Healthy Fats", f"{fats_g} g", f"{fats_g * 9} kcal")

    st.divider()

    WORKOUT_PLANS = {
        "Push / Pull / Legs (PPL - 6 Days)": {
            "Push (Chest, Shoulders, Triceps)": ["Barbell Bench Press: 4x8-10", "Incline Dumbbell Press: 3x10-12", "Overhead Shoulder Press: 4x8-10", "Lateral Raises: 4x15", "Tricep Rope Pushdowns: 3x12-15"],
            "Pull (Back, Biceps, Rear Delts)": ["Lat Pulldowns / Pull-Ups: 4x8-12", "Barbell / Seated Cable Row: 4x10", "Face Pulls: 3x15", "Barbell Bicep Curls: 3x10-12", "Hammer Curls: 3x12"],
            "Legs (Quads, Hamstrings, Calves)": ["Barbell Squats: 4x8-10", "Romanian Deadlifts: 3x10", "Leg Press: 3x12", "Leg Curls: 3x12-15", "Standing Calf Raises: 4x15"],
        },
        "Upper / Lower Split (4 Days)": {
            "Day 1 - Upper Strength": ["Bench Press: 4x6-8", "Bent-Over Barbell Row: 4x6-8", "Overhead Press: 3x8-10", "Lat Pulldowns: 3x10", "Bicep Curls + Tricep Dips: 3x12"],
            "Day 2 - Lower Strength": ["Back Squats: 4x6-8", "Deadlifts: 3x5-6", "Walking Lunges: 3x12/leg", "Seated Leg Curls: 3x12", "Plank & Hanging Leg Raises: 3 sets"],
            "Day 3 - Upper Hypertrophy": ["Incline Dumbbell Press: 4x10-12", "Chest-Supported Row: 4x10-12", "Dumbbell Lateral Raises: 3x15", "Cable Flyes: 3x15", "Preacher Curls + Skullcrushers: 3x12"],
            "Day 4 - Lower Hypertrophy": ["Leg Press: 4x12", "Romanian Deadlifts: 4x10", "Leg Extensions: 3x15", "Hip Thrusts: 3x12", "Calf Raises: 4x15-20"],
        },
        "Full Body Workout (3 Days)": {
            "Workout A": ["Squats: 3x8-10", "Bench Press: 3x8-10", "Barbell Rows: 3x10", "Lateral Raises: 3x15", "Plank: 3x60 sec"],
            "Workout B": ["Deadlifts: 3x6-8", "Overhead Press: 3x8-10", "Lat Pulldowns: 3x10-12", "Leg Curls: 3x12", "Bicep Curls: 3x12"],
            "Workout C": ["Incline Dumbbell Press: 3x10", "Leg Press: 3x12", "Seated Cable Row: 3x12", "Tricep Pushdowns: 3x12", "Hanging Knee Raises: 3x15"],
        },
        "Bro Split - Single Muscle/Day (5 Days)": {
            "Day 1 - Chest": ["Flat Bench Press: 4x8-10", "Incline Dumbbell Press: 4x10", "Cable Crossovers: 3x15", "Chest Dips: 3xFailure"],
            "Day 2 - Back": ["Deadlifts: 3x6-8", "Wide-Grip Lat Pulldowns: 4x10-12", "One-Arm Dumbbell Row: 3x10", "Straight-Arm Pulldowns: 3x15"],
            "Day 3 - Shoulders": ["Dumbbell Shoulder Press: 4x8-10", "Lateral Raises: 4x15", "Rear Delt Flyes: 4x15", "Barbell Shrugs: 3x12"],
            "Day 4 - Legs": ["Squats: 4x8-10", "Leg Press: 4x12", "Leg Extensions: 3x15", "Lying Leg Curls: 3x15", "Calf Raises: 4x15"],
            "Day 5 - Arms (Biceps & Triceps)": ["EZ-Bar Curls: 4x10", "Hammer Curls: 3x12", "Close-Grip Bench Press: 4x8-10", "Overhead Cable Tricep Extension: 3x12"],
        },
        "Home Workout - No Equipment (4 Days)": {
            "Upper Body Push & Core": ["Standard Push-Ups: 4x15-20", "Pike Push-Ups (Shoulders): 3x10-12", "Diamond Push-Ups (Triceps): 3x10-12", "Chair Dips: 3x15", "Plank & Mountain Climbers: 3x45 sec"],
            "Lower Body & Glutes": ["Bodyweight Squats: 4x20", "Reverse Lunges: 3x15/leg", "Bulgarian Split Squats: 3x12/leg", "Glute Bridges: 4x20", "Single-Leg Calf Raises: 3x20"],
            "Full Body Conditioning": ["Burpees: 4x12", "Jump Squats: 3x15", "Superman Holds (Lower Back): 3x30 sec", "Bicycle Crunches: 3x20", "High Knees: 3x45 sec"],
        },
        "HIIT & Fat Burn Cardio (5 Days)": {
            "HIIT Session 1 (Sprint Intervals)": ["5 min Warm-up Walk", "30 sec All-Out Sprint + 60 sec Slow Walk (Repeat 10x)", "5 min Cool-down"],
            "Circuit Training": ["Kettlebell / Dumbbell Swings: 40 sec", "Jump Rope: 40 sec", "Push-Ups: 40 sec", "Rest 60 sec (Repeat 5 Rounds)"],
            "LISS Steady Cardio": ["Incline Treadmill Walk (Speed 5.5, Incline 10): 40 min", "Core Finisher: 3 sets of Leg Raises & Planks"],
        },
    }

    col_w, col_m = st.columns([1.3, 1])
    with col_w:
        st.markdown(f"### Workout Routine: {workout_style}")
        for day_title, exercises in WORKOUT_PLANS[workout_style].items():
            with st.expander(f"💪 {day_title}", expanded=True):
                for ex in exercises:
                    st.write(f"- {ex}")

    with col_m:
        st.markdown("### Smart Meal Distribution")
        st.success(
            f"**Target: {protein_g}g Protein | {carbs_g}g Carbs | {fats_g}g Fats**\n\n"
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
        c5.metric("Total Protein", f"{total_protein} g")
        c6.metric("Total Carbs", f"{total_carbs} g")
        c7.metric("Total Fats", f"{total_fats} g")
        c8, c9 = st.columns(2)
        c8.metric("Steps", f"{st.session_state.steps:,}")
        c9.metric("Water", f"{st.session_state.water} L")
        st.divider()
        if st.button("Reset Day", use_container_width=True):
            st.session_state.meals = []
            st.session_state.workouts = []
            st.session_state.steps = 0
            st.session_state.water = 0.0
            st.rerun()
