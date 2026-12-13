import streamlit as st
import datetime

st.set_page_config(page_title="Daily Fitness & Calorie Planner", page_icon="💪")
st.title("💪 Daily Fitness & Calorie Planner")

if "target" not in st.session_state:
    st.session_state.target = 0.0
if "macros" not in st.session_state:
    st.session_state.macros = {"protein": 0, "carbs": 0, "fats": 0}
if "meals" not in st.session_state:
    st.session_state.meals = []
if "workouts" not in st.session_state:
    st.session_state.workouts = []
if "water" not in st.session_state:
    st.session_state.water = 0

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "1. Set Goal", 
    "2. Log Meal", 
    "3. Log Workout", 
    "4. Water Tracker", 
    "5. Daily Summary"
])

with tab1:
    w = st.number_input("Weight (kg)", min_value=1.0, value=75.0, step=1.0, format="%.0f")
    h = st.number_input("Height (cm)", min_value=1.0, value=190.0, step=1.0, format="%.0f")
    a = st.number_input("Age", min_value=1, value=19, step=1)
    g = st.radio("Gender", ["Male", "Female"])
    act = st.selectbox("Activity Level", ["Sedentary", "Lightly active", "Moderately active", "Very active"], index=2)
    gl = st.radio("Goal", ["Lose Weight (-500 kcal)", "Maintain Weight", "Gain Muscle (+500 kcal)"], index=1)

    if st.button("Calculate Target"):
        bmr = (10 * w) + (6.25 * h) - (5 * a) + (5 if g == "Male" else -161)
        multipliers = {"Sedentary": 1.2, "Lightly active": 1.375, "Moderately active": 1.55, "Very active": 1.725}
        tdee = bmr * multipliers[act]
        
        if gl == "Lose Weight (-500 kcal)":
            target = tdee - 500
            p_ratio, c_ratio, f_ratio = 0.35, 0.40, 0.25
        elif gl == "Gain Muscle (+500 kcal)":
            target = tdee + 500
            p_ratio, c_ratio, f_ratio = 0.30, 0.50, 0.20
        else:
            target = tdee
            p_ratio, c_ratio, f_ratio = 0.30, 0.45, 0.25

        st.session_state.target = round(target, 1)
        st.session_state.macros = {
            "protein": round((target * p_ratio) / 4),
            "carbs": round((target * c_ratio) / 4),
            "fats": round((target * f_ratio) / 9)
        }
        st.success(f"Daily Calorie Target: **{st.session_state.target} kcal**")
        st.info(
            f"🥩 **Protein:** {st.session_state.macros['protein']}g  |  "
            f"🍚 **Carbs:** {st.session_state.macros['carbs']}g  |  "
            f"🥑 **Fats:** {st.session_state.macros['fats']}g"
        )

with tab2:
    preset_foods = {
        "Custom Meal": (300.0, 20, 30, 10),
        "Chicken Breast (150g)": (248.0, 46, 0, 5),
        "White Rice (150g)": (195.0, 4, 42, 0),
        "2 Boiled Eggs": (155.0, 13, 1, 11),
        "Oats (80g)": (303.0, 11, 54, 5),
        "Tuna Can (Water)": (130.0, 29, 0, 1),
        "Banana (Medium)": (105.0, 1, 27, 0),
        "Whey Protein Scoop": (120.0, 24, 3, 1)
    }
    
    choice = st.selectbox("Quick Select Meal", list(preset_foods.keys()))
    def_cal, def_p, def_c, def_f = preset_foods[choice]
    
    if choice == "Custom Meal":
        m_name = st.text_input("Meal Name")
    else:
        m_name = st.text_input("Meal Name", value=choice)

    col1, col2 = st.columns(2)
    with col1:
        m_cal = st.number_input("Calories (kcal)", min_value=1.0, value=def_cal, step=10.0)
        m_prot = st.number_input("Protein (g)", min_value=0, value=def_p, step=1)
    with col2:
        m_carb = st.number_input("Carbs (g)", min_value=0, value=def_c, step=1)
        m_fat = st.number_input("Fats (g)", min_value=0, value=def_f, step=1)

    if st.button("Add Meal"):
        if m_name.strip():
            st.session_state.meals.append({
                "name": m_name.strip(),
                "calories": m_cal,
                "protein": m_prot,
                "carbs": m_carb,
                "fats": m_fat
            })
            st.success(f"Added '{m_name.strip()}' ({m_cal} kcal | {m_prot}g P)!")
        else:
            st.error("Please enter a valid meal name.")

with tab3:
    w_type = st.selectbox("Workout Type", ["Running", "Gym / Weights", "Walking", "Swimming", "Cycling", "Football"])
    w_min = st.number_input("Duration (minutes)", min_value=1.0, value=30.0, step=5.0, format="%.0f")
    if st.button("Add Workout"):
        rates = {
            "Running": 11.0, 
            "Gym / Weights": 7.0, 
            "Walking": 4.5, 
            "Swimming": 10.0, 
            "Cycling": 8.5, 
            "Football": 9.5
        }
        burned = round(w_min * rates[w_type], 1)
        st.session_state.workouts.append({"name": w_type, "minutes": w_min, "burned": burned})
        st.success(f"Logged '{w_type}' for {int(w_min)} mins (-{burned} kcal)!")

with tab4:
    st.subheader(f"💧 Water Intake: {st.session_state.water} / 3000 ml")
    st.progress(min(st.session_state.water / 3000, 1.0))
    
    w_col1, w_col2, w_col3 = st.columns(3)
    with w_col1:
        if st.button("+ 250 ml (Cup)"):
            st.session_state.water += 250
            st.rerun()
    with w_col2:
        if st.button("+ 500 ml (Bottle)"):
            st.session_state.water += 500
            st.rerun()
    with w_col3:
        if st.button("Reset Water"):
            st.session_state.water = 0
            st.rerun()

with tab5:
    if st.button("Generate Summary"):
        target = st.session_state.target
        eaten = round(sum(m["calories"] for m in st.session_state.meals), 1)
        tot_p = sum(m["protein"] for m in st.session_state.meals)
        tot_c = sum(m["carbs"] for m in st.session_state.meals)
        tot_f = sum(m["fats"] for m in st.session_state.meals)
        
        burned = round(sum(w["burned"] for w in st.session_state.workouts), 1)
        net = round(eaten - burned, 1)
        remaining = round(target - net, 1)
        today = datetime.date.today()

        st.info(
            f"**Date:** {today}  \n"
            f"**Target:** {target} kcal  \n"
            f"**Eaten:** {eaten} kcal  \n"
            f"**Burned:** {burned} kcal  \n"
            f"**Net Calories:** {net} kcal  \n"
            f"**Water:** {st.session_state.water} ml"
        )
        
        st.write(
            f"**Macros Consumed:** 🥩 Protein: `{tot_p}g / {st.session_state.macros['protein']}g` | "
            f"🍚 Carbs: `{tot_c}g / {st.session_state.macros['carbs']}g` | "
            f"🥑 Fats: `{tot_f}g / {st.session_state.macros['fats']}g`"
        )

        if remaining >= 0:
            st.success(f"You have {remaining} kcal remaining for today.")
        else:
            st.warning(f"You exceeded your target by {abs(remaining)} kcal.")

    if st.button("Reset Today's Log"):
        st.session_state.meals = []
        st.session_state.workouts = []
        st.session_state.water = 0
        st.warning("Today's log has been cleared!")
