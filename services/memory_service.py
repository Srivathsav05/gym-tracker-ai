import re

def detect_workout(user_message):
    """
    Detect if user message is workout related
    """

    workout_keywords = [
        "workout",
        "trained",
        "chest",
        "back",
        "legs",
        "shoulders",
        "biceps",
        "triceps",
        "gym",
        "exercise",
        "sets",
        "reps",
        "cardio"
    ]

    message = user_message.lower()

    for keyword in workout_keywords:
        if keyword in message:
            return True

    return False


def detect_meal(user_message):
    """
    Detect if user message is meal related
    """

    meal_keywords = [
        "ate",
        "breakfast",
        "lunch",
        "dinner",
        "meal",
        "eggs",
        "rice",
        "chicken",
        "protein",
        "milk",
        "banana",
        "oats",
        "food"
    ]

    message = user_message.lower()

    for keyword in meal_keywords:
        if keyword in message:
            return True

    return False



def detect_weight(user_message):
    """
    Detect weight updates
    """

    message = user_message.lower()

    patterns = [
        r"my weight is (\d+)",
        r"i weigh (\d+)",
        r"weight (\d+)"
    ]

    for pattern in patterns:

        match = re.search(pattern, message)

        if match:
            return float(match.group(1))

    return None