import random

def generate_data():
    return {
        "heart_rate": random.randint(70, 160),
        "calories": round(random.uniform(1, 10), 2),
        "steps": random.randint(5, 20),
        "exercise": random.choice(["Pushups", "Squats", "Running", "Rest"])
    }