import streamlit as st
import datetime
import plotly.graph_objects as go

st.set_page_config(page_title="Daily Fitness & Calorie Planner", page_icon="💪", layout="centered")

# Custom CSS (Dark Mode + Neon Green + Glassmorphism)
st.markdown("""
    <style>
    .stApp {
        background-color: #0B0F19;
        color: #F8FAFC;
        font-family: 'Inter', sans-serif;
    }
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    div[data-testid="stMetric"] {
        background: rgba(19, 26, 38, 0.75);
        border: 1px solid rgba(0, 230, 118, 0.25);
        border-radius: 16px;
        padding: 15px;
        box-shadow: 0 4px 15px rgba(0, 230, 118, 0.05);
        backdrop-filter: blur(10px);
    }
    div[data-testid="stMetricValue"] {
        color: #00E676;
        font-weight: 800;
        font-size: 1.55rem !important;
    }
    
    div.stButton > button {
        background: linear-gradient(135deg, #00E676 0%, #00B0FF 100%);
        color: #0B0F19;
        border-radius: 14px;
        font-weight: bold;
        border: none;
        padding: 0.65rem 1.2rem;
        width: 100%;
        box-shadow: 0 4px 15px rgba(0, 230, 118, 0.2);
        transition: all 0.2s ease;
    }
    div.stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0, 230, 118, 0.4);
        color: #000000;
    }
    
    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #00E676, #00B0FF);
    }
    
    button[data-baseweb="tab"] {
        color: #94A3B8;
        font-weight: 600;
        font-size: 0.95rem;
    }
    button[data-baseweb="tab"][aria-selected="true"] {
        color: #00E676 !important;
        border-bottom-color: #00E676 !important;
    }
    </style>
""", unsafe_allow_html=True)

# Helper function to safely display images if uploaded to GitHub
def show_img(path, caption=None):
    try:
        st.image(path, use_container_width=True, caption=caption)
    except Exception:
        pass

# 1. Main Header Banner
show_img("banner.jpg")

# Initialize Session State Variables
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
if "steps" not in st.session_state:
    st.session_state.steps = 0
if "steps_goal" not in st.session_state:
    st.session_state.steps_goal = 10000

# Navigation Tabs
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "🎯 Goal",
    "🥗 Meals",
    "🏋️ Workouts",
    "👣 Steps",
    "💧 Water",
    "📊 Summary"
])

# ==================== Tab 1: Goal & Macros Calculator ====================
with tab1:
    st.subheader("Calculate Your Daily Needs")
    with st.container(border=True):
        col_w, col_h = st.columns(2)
        with col_w:
            w = st.number_input("Weight (kg)", min_value=1.0, value=75.0, step=1.0, format="%.0f")
        with col_h:
            h = st.number_input("Height (cm)", min_value=1.0, value=180.0, step=1.0, format="%.0f")
        
        col_a, col_g = st.columns(2)
        with col_a:
            a = st.number_input("Age", min_value=1, value=20, step=1)
        with col_g:
            g = st.radio("Gender", ["Male", "Female"], horizontal=True)
            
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
        st.success("Target Calculated Successfully!")

    if st.session_state.target > 0:
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Target", f"{int(st.session_state.target)} kcal")
        c2.metric("Protein", f"{st.session_state.macros['protein']}g")
        c3.metric("Carbs", f"{st.session_state.macros['carbs']}g")
        c4.metric("Fats", f"{st.session_state.macros['fats']}g")

# ==================== Tab 2: Meals & Macros Tracker ====================
with tab2:
    st.subheader("Log Your Meals")
    show_img("protein_card.jpg")
    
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
    
    m_name = st.text_input("Meal Name", value="" if choice == "Custom Meal" else choice)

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
            st.success(f"Added '{m_name.strip()}' ({m_cal} kcal)!")
        else:
            st.error("Please enter a valid meal name.")

# ==================== Tab 3: Workouts Tracker ====================
with tab3:
    st.subheader("Log Your Workouts")
    show_img("run_card.jpg")
    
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

# ==================== Tab 4: Steps Tracker ====================
with tab4:
    st.subheader("Daily Steps Tracker")
    show_img("run_card.jpg")
    
    st.session_state.steps_goal = st.number_input(
        "Daily Steps Goal", 
        min_value=1000, 
        value=st.session_state.steps_goal, 
        step=500
    )
    
    steps_burned = round(st.session_state.steps * 0.04, 1)
    distance_km = round((st.session_state.steps * 0.76) / 1000, 2)
    steps_remaining = max(st.session_state.steps_goal - st.session_state.steps, 0)
    steps_progress = min(st.session_state.steps / st.session_state.steps_goal, 1.0)
    
    s1, s2, s3 = st.columns(3)
    s1.metric("Steps Today", f"{st.session_state.steps:,}")
    s2.metric("Distance", f"{distance_km} km")
    s3.metric("Burned (Steps)", f"{int(steps_burned)} kcal")
    
    st.progress(steps_progress)
    st.caption(f"Remaining to reach goal: **{steps_remaining:,} steps** ({int(steps_progress * 100)}% completed)")
    
    st.write("Quick Add Steps:")
    sc1, sc2, sc3 = st.columns(3)
    with sc1:
        if st.button("+ 500 Steps"):
            st.session_state.steps += 500
            st.rerun()
    with sc2:
        if st.button("+ 1,000 Steps"):
            st.session_state.steps += 1000
            st.rerun()
    with sc3:
        if st.button("+ 2,500 Steps"):
            st.session_state.steps += 2500
            st.rerun()
            
    custom_steps = st.number_input("Add Custom Steps", min_value=1, value=1000, step=100)
    c_add, c_reset = st.columns(2)
    with c_add:
        if st.button("Add Steps"):
            st.session_state.steps += int(custom_steps)
            st.rerun()
    with c_reset:
        if st.button("Reset Steps"):
            st.session_state.steps = 0
            st.rerun()

# ==================== Tab 5: Water Tracker ====================
with tab5:
    st.subheader("Water Tracker")
    show_img("water_card.jpg")
    
    st.metric("💧 Water Consumed", f"{st.session_state.water} / 3000 ml")
    st.progress(min(st.session_state.water / 3000, 1.0))
    
    w_col1, w_col2, w_col3 = st.columns(3)
    with w_col1:
        if st.button("+ 250 ml"):
            st.session_state.water += 250
            st.rerun()
    with w_col2:
        if st.button("+ 500 ml"):
            st.session_state.water += 500
            st.rerun()
    with w_col3:
        if st.button("Reset Water"):
            st.session_state.water = 0
            st.rerun()

# ==================== Tab 6: Daily Summary ====================
with tab6:
    st.subheader("Daily Analytics")
    show_img("calories_card.jpg")
    
    target = st.session_state.target
    eaten = round(sum(m["calories"] for m in st.session_state.meals), 1)
    tot_p = sum(m["protein"] for m in st.session_state.meals)
    tot_c = sum(m["carbs"] for m in st.session_state.meals)
    tot_f = sum(m["fats"] for m in st.session_state.meals)
    
    workout_burned = round(sum(w["burned"] for w in st.session_state.workouts), 1)
    steps_burned = round(st.session_state.steps * 0.04, 1)
    total_burned = round(workout_burned + steps_burned, 1)
    
    net = round(eaten - total_burned, 1)
    remaining = max(round(target - net, 1), 0.0)

    if target > 0:
        progress_pct = min(int((max(net, 0) / target) * 100), 100)
        fig = go.Figure(data=[go.Pie(
            labels=['Net Cal', 'Remaining'],
            values=[max(net, 0), remaining],
            hole=.75,
            marker_colors=['#00E676', '#1E293B'],
            textinfo='none',
            hoverinfo='none'
        )])
        fig.update_layout(
            showlegend=False,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            margin=dict(t=0, b=0, l=0, r=0),
            height=250,
            annotations=[
                dict(text=f"<b>{progress_pct}%</b>", x=0.5, y=0.58, font_size=30, font_color='#00E676', showarrow=False),
                dict(text=f"{int(net)} / {int(target)} kcal", x=0.5, y=0.42, font_size=13, font_color='#94A3B8', showarrow=False)
            ]
        )
        st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})

    col_m1, col_m2, col_m3 = st.columns(3)
    col_m1.metric("Eaten", f"{int(eaten)} kcal")
    col_m2.metric("Total Burned", f"{int(total_burned)} kcal")
    col_m3.metric("Net Calories", f"{int(net)} kcal")

    col_s1, col_s2 = st.columns(2)
    col_s1.metric("Steps Burn", f"{int(steps_burned)} kcal")
    col_s2.metric("Workouts Burn", f"{int(workout_burned)} kcal")

    col_p, col_c, col_f = st.columns(3)
    col_p.metric("Protein", f"{tot_p} / {st.session_state.macros['protein']}g")
    col_c.metric("Carbs", f"{tot_c} / {st.session_state.macros['carbs']}g")
    col_f.metric("Fats", f"{tot_f} / {st.session_state.macros['fats']}g")

    st.caption(f"Date: {datetime.date.today()}")
    
    if st.button("Reset Today's Log"):
        st.session_state.meals = []
        st.session_state.workouts = []
        st.session_state.water = 0
        st.session_state.steps = 0
        st.warning("Today's log has been cleared!")
        st.rerun()
