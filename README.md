# 🏃 VitalMetrics — Health Analytics App

A full-stack health analytics app built with **Python FastAPI** + **Vue.js**.

## Features
- **BMI** with visual gauge
- **Body Fat %** estimation
- **BMR** (Basal Metabolic Rate)
- **TDEE** (Total Daily Energy Expenditure)
- **Target Calories** with goal adjustment (lose/maintain/gain)
- **Macronutrient breakdown** (Protein / Carbs / Fat)
- **Ideal weight range** with current position indicator
- **Daily water intake** recommendation
- **Metabolic age** estimation
- **Personalized recommendations** based on goal, diet, and medical conditions

## Project Structure
```
health-app/
├── backend/
│   ├── main.py          # FastAPI app with all health calculations
│   └── requirements.txt
└── frontend/
    └── index.html       # Vue.js single-file app (no build step needed)
```

## Setup & Run

### 1. Backend (Python)
```bash
cd backend

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate      # macOS/Linux
venv\Scripts\activate         # Windows

# Install dependencies
pip install -r requirements.txt

# Run the server
uvicorn main:app --reload --port 8000
```
Backend will be available at: http://localhost:8000

### 2. Frontend (Vue.js)
Simply open the file in your browser — **no build step needed!**

```bash
# Option A: Open directly
open frontend/index.html

# Option B: Serve with Python
cd frontend
python -m http.server 3000
# Then open http://localhost:3000
```

## API Reference

### POST `/analyze`
**Request body:**
```json
{
  "weight_kg": 80,
  "height_cm": 175,
  "age": 30,
  "gender": "male",
  "activity_level": "moderate",
  "goal": "lose",
  "dietary_preference": "balanced",
  "medical_conditions": ["diabetes"]
}
```

**Activity levels:** `sedentary` | `light` | `moderate` | `active` | `very_active`

**Goals:** `lose` | `maintain` | `gain`

**Diet preferences:** `balanced` | `vegan` | `keto` | `paleo`

**Medical conditions:** `diabetes` | `hypertension` | `high_cholesterol` | `thyroid` | `pcos` | `ibs`

### GET `/`
Health check endpoint.

## Formulas Used
- **BMI**: weight(kg) / height(m)²
- **Body Fat**: Deurenberg formula
- **BMR**: Mifflin-St Jeor equation
- **TDEE**: BMR × activity multiplier
- **Macros**: Diet-specific ratio presets
- **Ideal Weight**: Devine formula
- **Water**: 33ml per kg of bodyweight
- **Metabolic Age**: BMR comparison vs population averages
