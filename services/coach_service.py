from database.db import get_workouts, get_meals
from services.gemini_service import get_gemini_response
import re

def generate_daily_summary():

    # Get workout history
    workouts = get_workouts()

    # Get meal history
    meals = get_meals()

    # Convert data into text
    workout_text = ""

    for workout in workouts[-5:]:
        workout_text += f"- {workout[0]}\n"

    meal_text = ""

    for meal in meals[-5:]:
        meal_text += f"- {meal[0]}\n"

    # Create AI prompt
    summary_prompt = f"""
    Analyze today's fitness activities.

    Workouts:
    {workout_text}

    Meals:
    {meal_text}

    Give:
    1. Fitness summary
    2. Diet feedback
    3. Workout feedback
    4. Recovery suggestions
    5. Improvements for tomorrow

    Keep response motivational and beginner friendly.
    """

    # Get AI summary
    summary = get_gemini_response(summary_prompt, [])

    return summary



def estimate_meal_nutrition(meal_text):

    nutrition_prompt = f"""
    Analyze this meal:

    {meal_text}

    Estimate:
    - Calories
    - Protein
    - Carbs
    - Fats

    Return in this EXACT format:

    Calories: xxx
    Protein: xxx
    Carbs: xxx
    Fats: xxx
    """

    response = get_gemini_response(nutrition_prompt, [])

    # Extract values using regex
    calories = re.search(r"Calories:\s*(.*)", response)
    protein = re.search(r"Protein:\s*(.*)", response)
    carbs = re.search(r"Carbs:\s*(.*)", response)
    fats = re.search(r"Fats:\s*(.*)", response)

    return {
        "response": response,
        "calories": calories.group(1) if calories else "N/A",
        "protein": protein.group(1) if protein else "N/A",
        "carbs": carbs.group(1) if carbs else "N/A",
        "fats": fats.group(1) if fats else "N/A"
    }