import streamlit as st

from services.gemini_service import get_gemini_response

from services.coach_service import (
    generate_daily_summary,
    estimate_meal_nutrition
)

from services.memory_service import detect_workout, detect_meal, detect_weight
from database.db import save_weight, get_weights

import pandas as pd
import plotly.express as px

from database.db import (
    save_chat,
    get_chat_history,
    save_workout,
    save_meal,
    get_workouts,
    get_meals
)

# ====================================
# PAGE SETTINGS
# ====================================

st.set_page_config(
    page_title="AI Gym Tracker",
    page_icon="💪",
    layout="wide"
)

# ====================================
# SIDEBAR
# ====================================

st.sidebar.title("🏋 AI Gym Dashboard")

page = st.sidebar.radio(
    "Go To",
    [
        "AI Coach Chat",
        "Workout History",
        "Meal History",
        "Daily Summary",
        "Analytics Dashboard",
        "Weight Tracker"
    ]
)

# ====================================
# AI CHAT PAGE
# ====================================

if page == "AI Coach Chat":

    st.title("💪 AI Gym Tracker Coach")

    st.write("Your personal AI fitness coach")

    # Load history
    chat_history = get_chat_history()

    # Show chats
    for user_msg, ai_msg in chat_history:

        with st.chat_message("user"):
            st.write(user_msg)

        with st.chat_message("assistant"):
            st.write(ai_msg)

    # Chat input
    user_input = st.chat_input("Type your fitness message...")

    if user_input:

        # --------------------------------
        # SAVE WORKOUTS
        # --------------------------------
        if detect_workout(user_input):
            save_workout(user_input)

        # --------------------------------
        # SAVE MEALS
        # --------------------------------
        if detect_meal(user_input):

            nutrition_data = estimate_meal_nutrition(user_input)

            save_meal(
                user_input,
                nutrition_data["calories"],
                nutrition_data["protein"],
                nutrition_data["carbs"],
                nutrition_data["fats"]
            )

        # Show user message
        with st.chat_message("user"):
            st.write(user_input)

        # Get AI response
        response = get_gemini_response(user_input, chat_history)

        # Show AI response
        with st.chat_message("assistant"):
            st.write(response)

        # Save chat
        save_chat(user_input, response)

        # --------------------------------
        # WEIGHT DETECTION
        # --------------------------------

        weight = detect_weight(user_input)

        if weight:
            save_weight(weight)

# ====================================
# WORKOUT PAGE
# ====================================

elif page == "Workout History":

    st.title("🏋 Workout History")

    workouts = get_workouts()

    if workouts:

        for workout in workouts:
            st.success(workout[0])

    else:
        st.info("No workouts saved yet.")

# ====================================
# MEAL PAGE
# ====================================

elif page == "Meal History":

    st.title("🍽 Meal History")

    meals = get_meals()

    if meals:

       for meal in meals:
        st.success(f"""
        🍽 Meal: {meal[0]}

        🔥 Calories: {meal[1]}
        💪 Protein: {meal[2]}
        🍚 Carbs: {meal[3]}
        🥑 Fats: {meal[4]}
        """)

    else:
        st.info("No meals saved yet.")

# ====================================
# DAILY SUMMARY PAGE
# ====================================

elif page == "Daily Summary":

    st.title("📊 Daily AI Fitness Summary")

    st.write("AI-generated insights from your workouts and meals")

    if st.button("Generate Daily Summary"):

        with st.spinner("Analyzing your fitness data..."):

            summary = generate_daily_summary()

            st.success(summary)

# ====================================
# ANALYTICS DASHBOARD
# ====================================

elif page == "Analytics Dashboard":

    st.title("📈 Fitness Analytics Dashboard")

    # ====================================
    # WORKOUT ANALYTICS
    # ====================================

    workouts = get_workouts()

    st.subheader("🏋 Workout Analytics")

    total_workouts = len(workouts)

    st.metric(
        label="Total Workouts",
        value=total_workouts
    )

    # ====================================
    # MEAL ANALYTICS
    # ====================================

    meals = get_meals()

    st.subheader("🍽 Nutrition Analytics")

    if meals:

        meal_data = []

        for meal in meals:

            try:
                calories = int(
                    ''.join(filter(str.isdigit, str(meal[1])))
                )

                protein = int(
                    ''.join(filter(str.isdigit, str(meal[2])))
                )

            except:
                calories = 0
                protein = 0

            meal_data.append({
                "Meal": meal[0],
                "Calories": calories,
                "Protein": protein
            })

        # Create dataframe
        df = pd.DataFrame(meal_data)

        # ====================================
        # TOTAL METRICS
        # ====================================

        total_calories = df["Calories"].sum()
        total_protein = df["Protein"].sum()

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Total Calories",
                total_calories
            )

        with col2:
            st.metric(
                "Total Protein",
                f"{total_protein} g"
            )

        # ====================================
        # CALORIES CHART
        # ====================================

        st.subheader("🔥 Calories Per Meal")

        calorie_chart = px.bar(
            df,
            x="Meal",
            y="Calories",
            title="Calories Breakdown"
        )

        st.plotly_chart(
            calorie_chart,
            use_container_width=True
        )

        # ====================================
        # PROTEIN CHART
        # ====================================

        st.subheader("💪 Protein Per Meal")

        protein_chart = px.line(
            df,
            x="Meal",
            y="Protein",
            title="Protein Intake"
        )

        st.plotly_chart(
            protein_chart,
            use_container_width=True
        )

    else:
        st.info("No meal data available.")

# ====================================
# WEIGHT TRACKER PAGE
# ====================================

elif page == "Weight Tracker":

    st.title("⚖ Weight Tracker")

    weights = get_weights()

    if weights:

        weight_values = [w[0] for w in weights]

        latest_weight = weight_values[-1]

        st.metric(
            label="Current Weight",
            value=f"{latest_weight} kg"
        )

        # ====================================
        # BMI CALCULATOR
        # ====================================

        st.subheader("📏 BMI Calculator")

        height = st.number_input(
            "Enter your height (in meters)",
            min_value=1.0,
            max_value=2.5,
            value=1.75
        )

        bmi = latest_weight / (height ** 2)

        st.metric(
            label="Your BMI",
            value=round(bmi, 2)
        )

        # ====================================
        # WEIGHT CHART
        # ====================================

        st.subheader("📈 Weight Progress")

        df = pd.DataFrame({
            "Entry": list(range(1, len(weight_values)+1)),
            "Weight": weight_values
        })

        chart = px.line(
            df,
            x="Entry",
            y="Weight",
            title="Weight Progress"
        )

        st.plotly_chart(
            chart,
            use_container_width=True
        )

    else:
        st.info("No weight records found.")