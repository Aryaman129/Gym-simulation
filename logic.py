def get_recommendation(hr):
    if hr > 150:
        return "⚠️ Danger: High heart rate!"
    elif hr > 130:
        return "Slow down a bit"
    elif hr < 90:
        return "Increase intensity"
    return "Good workout pace"

def get_calorie_feedback(cal):
    if cal > 8:
        return "🔥 Excellent burn!"
    elif cal > 4:
        return "👍 Good effort"
    return "💤 Low activity"