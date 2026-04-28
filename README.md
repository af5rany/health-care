# VitalMetrics — Health Analytics App

A full-stack health analytics app built with **Python FastAPI** + **Vue 3** (Vite).

Enter your body stats and get a complete metabolic profile: BMI, body fat %, BMR, TDEE, target calories, macronutrient plan, ideal weight range, water intake, metabolic age, and personalized recommendations.

## Project Structure

```
├── backend/
│   ├── main.py              # FastAPI app — all health calculation logic
│   └── requirements.txt
└── health-frontend/
    ├── index.html            # Vite entry point
    ├── main.js               # Vue app bootstrap
    ├── style.css             # Global styles & design tokens
    ├── App.vue               # Root component (form ↔ results flow)
    ├── vite.config.js        # Dev server config, API proxy
    ├── composables/
    │   └── useHealthApi.js   # API composable (axios → /api/analyze)
    └── components/
        ├── AppHeader.vue     # Hero header
        ├── HealthForm.vue    # 3-step input wizard
        ├── FormField.vue     # Reusable form field wrapper
        ├── ResultsDashboard.vue  # Results layout
        ├── SectionTitle.vue  # Section heading
        └── cards/            # Dashboard metric cards
            ├── BmiCard.vue
            ├── BodyFatCard.vue
            ├── CalorieCard.vue
            ├── MacroCard.vue
            ├── MetabolicAge.vue
            ├── RecoCard.vue
            ├── WaterCard.vue
            └── WeightCard.vue
```

## Setup & Run

### Prerequisites

- Python 3.9+
- Node.js 18+

### 1. Backend

```bash
cd backend

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate      # macOS/Linux
# venv\Scripts\activate       # Windows

# Install dependencies
pip install -r requirements.txt

# Start the server
uvicorn main:app --reload --port 8000
```

Backend runs at **http://localhost:8000**.

### 2. Frontend

```bash
cd health-frontend

# Install dependencies
npm install

# Start dev server
npm run dev
```

Frontend runs at **http://localhost:5173**. The Vite dev server proxies `/api/*` requests to the backend on port 8000, so **both servers must be running**.

### Production Build

```bash
cd health-frontend
npm run build    # outputs to dist/
npm run preview  # preview the build locally
```

## API Reference

### `GET /`

Health check. Returns `{"status": "Health Analytics API running"}`.

### `POST /analyze`

Accepts a JSON body and returns all computed health metrics.

**Request:**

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

| Field | Type | Values |
|-------|------|--------|
| `gender` | string | `male`, `female` |
| `activity_level` | string | `sedentary`, `light`, `moderate`, `active`, `very_active` |
| `goal` | string | `lose`, `maintain`, `gain` |
| `dietary_preference` | string (optional) | `balanced`, `vegan`, `keto`, `paleo` |
| `medical_conditions` | string[] (optional) | `diabetes`, `hypertension`, `high_cholesterol`, `thyroid`, `pcos`, `ibs` |

**Response** includes: `bmi`, `body_fat_pct`, `bmr`, `tdee`, `target_calories`, `macros`, `ideal_weight`, `water_liters`, `metabolic_age`, `recommendations`.

## Formulas

| Metric | Formula |
|--------|---------|
| BMI | weight(kg) / height(m)² |
| Body Fat | Deurenberg formula |
| BMR | Mifflin-St Jeor equation |
| TDEE | BMR × activity multiplier |
| Macros | Diet-specific ratio presets |
| Ideal Weight | Devine formula |
| Water | 33ml per kg bodyweight |
| Metabolic Age | BMR comparison vs population averages |
