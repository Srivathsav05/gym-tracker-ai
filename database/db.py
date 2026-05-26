import sqlite3

# ==========================================
# DATABASE CONNECTION
# ==========================================

conn = sqlite3.connect(
    "database/gym_tracker.db",
    check_same_thread=False
)

cursor = conn.cursor()

# ==========================================
# CHAT HISTORY TABLE
# ==========================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS chat_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_message TEXT,
    ai_response TEXT
)
""")

# ==========================================
# WORKOUT TABLE
# ==========================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS workouts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    workout_text TEXT
)
""")

# ==========================================
# MEALS TABLE
# ==========================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS meals (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    meal_text TEXT,
    calories TEXT,
    protein TEXT,
    carbs TEXT,
    fats TEXT
)
""")

# ==========================================
# WEIGHT TABLE
# ==========================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS weight_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    weight REAL
)
""")

# Save changes
conn.commit()

# ==========================================
# CHAT FUNCTIONS
# ==========================================

def save_chat(user_message, ai_response):

    cursor.execute(
        """
        INSERT INTO chat_history (
            user_message,
            ai_response
        )
        VALUES (?, ?)
        """,
        (user_message, ai_response)
    )

    conn.commit()


def get_chat_history():

    cursor.execute(
        """
        SELECT user_message, ai_response
        FROM chat_history
        """
    )

    return cursor.fetchall()

# ==========================================
# WORKOUT FUNCTIONS
# ==========================================

def save_workout(workout_text):

    cursor.execute(
        """
        INSERT INTO workouts (workout_text)
        VALUES (?)
        """,
        (workout_text,)
    )

    conn.commit()


def get_workouts():

    cursor.execute(
        """
        SELECT workout_text
        FROM workouts
        """
    )

    return cursor.fetchall()

# ==========================================
# MEAL FUNCTIONS
# ==========================================

def save_meal(meal_text, calories, protein, carbs, fats):

    cursor.execute(
        """
        INSERT INTO meals (
            meal_text,
            calories,
            protein,
            carbs,
            fats
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            meal_text,
            calories,
            protein,
            carbs,
            fats
        )
    )

    conn.commit()


def get_meals():

    cursor.execute(
        """
        SELECT meal_text, calories, protein, carbs, fats
        FROM meals
        """
    )

    return cursor.fetchall()

# ==========================================
# WEIGHT FUNCTIONS
# ==========================================

def save_weight(weight):

    cursor.execute(
        """
        INSERT INTO weight_logs (weight)
        VALUES (?)
        """,
        (weight,)
    )

    conn.commit()


def get_weights():

    cursor.execute(
        """
        SELECT weight
        FROM weight_logs
        """
    )

    return cursor.fetchall()

