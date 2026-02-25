from flask import Flask, render_template, request
import random

app = Flask(__name__)

def generate_workout(goal, level, equipment):
    workouts = {
        "weight_loss": {
            "beginner": ["Brisk Walking - 20 min", "Bodyweight Squats - 3x10", "Jumping Jacks - 3x15"],
            "intermediate": ["HIIT - 20 min", "Pushups - 3x15", "Lunges - 3x12"],
            "advanced": ["Burpees - 4x15", "Mountain Climbers - 4x20", "Sprint Intervals - 20 min"]
        },
        "muscle_gain": {
            "beginner": ["Pushups - 3x10", "Bodyweight Squats - 3x10", "Plank - 30 sec"],
            "intermediate": ["Bench Press - 3x10", "Deadlift - 3x8", "Pullups - 3x8"],
            "advanced": ["Heavy Squats - 5x5", "Deadlift - 5x5", "Weighted Pullups - 4x8"]
        }
    }

    return workouts.get(goal, {}).get(level, ["Basic Stretching - 15 min"])


def generate_diet(goal, culture, budget):
    if culture == "indian":
        meals = {
            "weight_loss": ["Oats Upma", "Dal + Brown Rice", "Vegetable Sabzi + Roti"],
            "muscle_gain": ["Paneer Bhurji", "Dal + Rice", "Egg Curry + Roti"]
        }
    else:
        meals = {
            "weight_loss": ["Grilled Chicken Salad", "Oatmeal", "Vegetable Soup"],
            "muscle_gain": ["Chicken Breast + Rice", "Egg Omelette", "Peanut Butter Toast"]
        }

    if budget == "low":
        return meals.get(goal, [])[:2]
    else:
        return meals.get(goal, [])


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    name = request.form["name"]
    age = request.form["age"]
    goal = request.form["goal"]
    level = request.form["level"]
    culture = request.form["culture"]
    budget = request.form["budget"]
    equipment = request.form["equipment"]

    workout_plan = generate_workout(goal, level, equipment)
    diet_plan = generate_diet(goal, culture, budget)

    return render_template("result.html",
                           name=name,
                           workout=workout_plan,
                           diet=diet_plan)


if __name__ == "__main__":
    app.run(debug=True)