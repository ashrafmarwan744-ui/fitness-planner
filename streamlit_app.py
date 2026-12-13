import streamlit as st
import datetime

st.set_page_config(page_title="Daily Fitness & Calorie Planner", page_icon="💪")
st.title("💪 Daily Fitness & Calorie Planner")

if "target" not in st.session_state:
    st.session_state.target = 0.0
if "meals" not in st.session_state:
    st.session_state.meals = []
if "workouts" not in st.session_state:
    st.session_state.workouts = []

tab1, tab2, tab3, tab4 = st.tabs(["1. Set Goal", "2. Log Meal", "3. Log Workout", "4. Daily Summary"])

with tab1:
    w = st.number_input("Weight (kg)", min_value=1.0, value=75.0)
    h = st.number_input("Height (cm)", min_value=1.0, value=190.0)
    a = st.number_input("Age", min_value=1, value=19)
    g = st.radio("Gender", ["Male", "Female"])
    act = st.selectbox("Activity Level", ["Sedentary", "Lightly active", "Moderately active", "Very active"], index=2)
    gl = st.radio("Goal", ["Lose Weight (-500 kcal)", "Maintain Weight", "Gain Muscle (+500 kcal)"], index=1)

    if st.button("Calculate Target"):
        bmr = (10 * w) + (6.25 * h) - (5 * a) + (5 if g == "Male" else -161)
        multipliers = {"Sedentary": 1.2, "Lightly active": 1.375, "Moderately active": 1.55, "Very active": 1.725}
        tdee = bmr * multipliers[act]
        if gl == "Lose Weight (-500 kcal)":
            target = tdee - 500
        elif gl == "Gain Muscle (+500 kcal)":
            target = tdee + 500
        else:
            target = tdee
        st.session_state.target = round(target, 2)
        st.success(f"Your Daily Calorie Target is: {st.session_state.target} kcal")

with tab2:
    m_name = st.text_input("Meal Name")
    m_cal = st.number_input("Calories", min_value=1.0, value=300.0)
    if st.button("Add Meal"):
        if m_name.strip():
            st.session_state.meals.append({"name": m_name.strip(), "calories": m_cal})
            st.success(f"Added '{m_name.strip()}' ({m_cal} kcal)!")
        else:
            st.error("Please enter a valid meal name.")

with tab3:
    w_type = st.selectbox("Workout Type", ["Running", "Gym / Weights", "Walking", "Swimming"])
    w_min = st.number_input("Duration (minutes)", min_value=1.0, value=30.0)
    if st.button("Add Workout"):
        rates = {"Running": 11.0, "Gym / Weights": 7.0, "Walking": 4.5, "Swimming": 10.0}
        burned = round(w_min * rates[w_type], 2)
        st.session_state.workouts.append({"name": w_type, "minutes": w_min, "burned": burned})
        st.success(f"Logged '{w_type}' for {w_min} mins (-{burned} kcal)!")

with tab4:
    if st.button("Generate Summary"):
        target = st.session_state.target
        eaten = round(sum(m["calories"] for m in st.session_state.meals), 2)
        burned = round(sum(w["burned"] for w in st.session_state.workouts), 2)
        net = round(eaten - burned, 2)
        remaining = round(target - net, 2)
        today = datetime.date.today()

        st.info(
            f"**Date:** {today}  \n"
            f"**Target:** {target} kcal  \n"
            f"**Eaten:** {eaten} kcal  \n"
            f"**Burned:** {burned} kcal  \n"
            f"**Net:** {net} kcal"
        )
        if remaining >= 0:
            st.success(f"You have {remaining} kcal remaining for today.")
        else:
            st.warning(f"You exceeded your target by {abs(remaining)} kcal.")

    if st.button("Reset Today's Log"):
        st.session_state.meals = []
        st.session_state.workouts = []
        st.warning("Today's log has been cleared!")
