from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import math

app = FastAPI(title="Health Analytics API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class HealthInput(BaseModel):
    weight_kg: float
    height_cm: float
    age: int
    gender: str  # "male" | "female"
    activity_level: str  # sedentary | light | moderate | active | very_active
    goal: str  # lose | maintain | gain
    dietary_preference: Optional[str] = "balanced"  # balanced | vegan | keto | paleo
    medical_conditions: Optional[list[str]] = []

def calc_bmi(weight_kg, height_cm):
    h_m = height_cm / 100
    bmi = weight_kg / (h_m ** 2)
    if bmi < 18.5:
        category = "Underweight"
        color = "#60a5fa"
    elif bmi < 25:
        category = "Normal weight"
        color = "#34d399"
    elif bmi < 30:
        category = "Overweight"
        color = "#fbbf24"
    else:
        category = "Obese"
        color = "#f87171"
    return round(bmi, 1), category, color

def calc_body_fat(bmi, age, gender):
    if gender == "male":
        bf = (1.20 * bmi) + (0.23 * age) - 16.2
    else:
        bf = (1.20 * bmi) + (0.23 * age) - 5.4
    return round(max(bf, 5), 1)

def calc_bmr(weight_kg, height_cm, age, gender):
    if gender == "male":
        return round(88.362 + (13.397 * weight_kg) + (4.799 * height_cm) - (5.677 * age))
    else:
        return round(447.593 + (9.247 * weight_kg) + (3.098 * height_cm) - (4.330 * age))

def calc_tdee(bmr, activity_level):
    multipliers = {
        "sedentary": 1.2,
        "light": 1.375,
        "moderate": 1.55,
        "active": 1.725,
        "very_active": 1.9,
    }
    return round(bmr * multipliers.get(activity_level, 1.2))

def calc_target_calories(tdee, goal):
    if goal == "lose":
        return tdee - 500
    elif goal == "gain":
        return tdee + 300
    return tdee

def calc_macros(calories, dietary_preference, goal):
    presets = {
        "balanced": {"protein": 0.30, "carbs": 0.40, "fat": 0.30},
        "keto":     {"protein": 0.25, "carbs": 0.05, "fat": 0.70},
        "vegan":    {"protein": 0.20, "carbs": 0.55, "fat": 0.25},
        "paleo":    {"protein": 0.35, "carbs": 0.30, "fat": 0.35},
    }
    ratio = presets.get(dietary_preference, presets["balanced"])
    if goal == "lose":
        ratio["protein"] = min(ratio["protein"] + 0.05, 0.40)
    protein_g = round((calories * ratio["protein"]) / 4)
    carbs_g   = round((calories * ratio["carbs"]) / 4)
    fat_g     = round((calories * ratio["fat"]) / 9)
    return {"protein_g": protein_g, "carbs_g": carbs_g, "fat_g": fat_g, "ratio": ratio}

def calc_ideal_weight(height_cm, gender):
    h_in = height_cm / 2.54
    if gender == "male":
        base = 50 + 2.3 * (h_in - 60)
    else:
        base = 45.5 + 2.3 * (h_in - 60)
    return {"min_kg": round(base * 0.9, 1), "ideal_kg": round(base, 1), "max_kg": round(base * 1.1, 1)}

def calc_water_intake(weight_kg, activity_level, medical_conditions):
    base = weight_kg * 0.033
    if activity_level in ["active", "very_active"]:
        base += 0.5
    if "hypertension" in medical_conditions:
        base = min(base, 2.5)
    return round(base, 1)

def calc_metabolic_age(bmr, age, gender):
    if gender == "male":
        avg_bmr_per_decade = {20: 1900, 30: 1860, 40: 1800, 50: 1730, 60: 1640}
    else:
        avg_bmr_per_decade = {20: 1550, 30: 1510, 40: 1460, 50: 1390, 60: 1310}
    for decade in sorted(avg_bmr_per_decade.keys(), reverse=True):
        if bmr >= avg_bmr_per_decade[decade]:
            return decade
    return age + 10

def get_recommendations(data: HealthInput, bmi, body_fat, target_calories, macros, water):
    tips = []
    if bmi >= 30:
        tips.append({"icon": "🏃", "title": "Start Moving", "text": "Aim for 30 min of moderate cardio daily. Even brisk walking helps lower BMI significantly."})
    if bmi < 18.5:
        tips.append({"icon": "🍽️", "title": "Increase Calories", "text": "Focus on calorie-dense, nutritious foods like nuts, avocado, and whole grains."})
    if data.goal == "lose":
        tips.append({"icon": "⚖️", "title": "500 kcal Deficit", "text": f"Target {target_calories} kcal/day. This creates a safe deficit for ~0.5 kg/week loss."})
    if data.goal == "gain":
        tips.append({"icon": "💪", "title": "Lean Bulk", "text": f"Eat {target_calories} kcal/day with resistance training 3–4x/week to build muscle."})
    if data.dietary_preference == "keto":
        tips.append({"icon": "🥑", "title": "Keto Tips", "text": "Keep carbs under 50g. Prioritize healthy fats: olive oil, avocado, fatty fish."})
    if data.dietary_preference == "vegan":
        tips.append({"icon": "🌱", "title": "Protein Priority", "text": "Combine legumes + grains for complete proteins. Consider B12 supplementation."})
    if "diabetes" in (data.medical_conditions or []):
        tips.append({"icon": "🩺", "title": "Blood Sugar Control", "text": "Prefer low-GI carbs, spread meals evenly, and monitor carb intake closely."})
    if "hypertension" in (data.medical_conditions or []):
        tips.append({"icon": "❤️", "title": "Heart Health", "text": "Reduce sodium intake below 2,300mg/day. Increase potassium-rich foods like bananas."})
    tips.append({"icon": "💧", "title": "Hydration Goal", "text": f"Drink {water}L of water per day. Start each meal with a full glass."})
    if body_fat > 25 and data.gender == "male":
        tips.append({"icon": "🔥", "title": "Reduce Body Fat", "text": "Strength training 3x/week boosts metabolism and helps reduce visceral fat."})
    return tips[:6]

@app.post("/analyze")
def analyze(data: HealthInput):
    bmi, bmi_category, bmi_color = calc_bmi(data.weight_kg, data.height_cm)
    body_fat = calc_body_fat(bmi, data.age, data.gender)
    bmr = calc_bmr(data.weight_kg, data.height_cm, data.age, data.gender)
    tdee = calc_tdee(bmr, data.activity_level)
    target_calories = calc_target_calories(tdee, data.goal)
    macros = calc_macros(target_calories, data.dietary_preference, data.goal)
    ideal_weight = calc_ideal_weight(data.height_cm, data.gender)
    water = calc_water_intake(data.weight_kg, data.activity_level, data.medical_conditions or [])
    metabolic_age = calc_metabolic_age(bmr, data.age, data.gender)
    recommendations = get_recommendations(data, bmi, body_fat, target_calories, macros, water)

    return {
        "bmi": {"value": bmi, "category": bmi_category, "color": bmi_color},
        "body_fat_pct": body_fat,
        "bmr": bmr,
        "tdee": tdee,
        "target_calories": target_calories,
        "macros": macros,
        "ideal_weight": ideal_weight,
        "water_liters": water,
        "metabolic_age": metabolic_age,
        "recommendations": recommendations,
    }

@app.get("/")
def root():
    return {"status": "Health Analytics API running"}
