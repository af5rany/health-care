# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

VitalMetrics — full-stack health analytics app. Python FastAPI backend + Vue 3 frontend (Vite).
Single API endpoint (`POST /analyze`) computes BMI, body fat, BMR, TDEE, target calories, macros, ideal weight, water intake, metabolic age, and personalized recommendations.

## Commands

### Backend
```bash
cd backend
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

### Frontend
```bash
cd frontend
npm install
npm run dev      # dev server on :5173, proxies /api → :8000
npm run build    # production build
npm run preview  # preview production build
```

## Architecture

### Backend (`backend/main.py`)
Single-file FastAPI app. All health calculation functions are module-level (`calc_bmi`, `calc_body_fat`, `calc_bmr`, `calc_tdee`, `calc_target_calories`, `calc_macros`, `calc_ideal_weight`, `calc_water_intake`, `calc_metabolic_age`, `get_recommendations`). Input validated via Pydantic `HealthInput` model. CORS is open (`*`).

Key formulas: Deurenberg (body fat), Mifflin-St Jeor (BMR), Devine (ideal weight).

### Frontend (Vue 3 + Vite)
- `App.vue` — root component, orchestrates form → results flow
- `HealthForm.vue` — 3-step wizard (Body Stats → Lifestyle → Diet & Health)
- `ResultsDashboard.vue` — displays results in card grid (imports card components from `./cards/`)
- `useHealthApi.js` — composable wrapping axios calls to `/api/analyze`
- `vite.config.js` — proxies `/api` → `http://localhost:8000` (strips `/api` prefix)

### Known Issues
- `App.vue` imports from `./components/` and `./composables/` subdirectories, but all `.vue` and `.js` files are flat in `frontend/`. Either imports need fixing or files need moving into those subdirectories.
- No `index.html` or `main.js` entry point exists — required by Vite to run.
- `ResultsDashboard.vue` imports card sub-components (`BmiCard`, `BodyFatCard`, `CalorieCard`, `WaterCard`, `MetabolicAge`, `MacroCard`, `WeightCard`, `RecoCard`) and helpers (`SectionTitle`, `FormField`, `AppHeader`) that don't exist yet.

## API

- `GET /` — health check
- `POST /analyze` — accepts `HealthInput` JSON, returns all computed metrics
- Activity levels: `sedentary`, `light`, `moderate`, `active`, `very_active`
- Goals: `lose`, `maintain`, `gain`
- Diets: `balanced`, `vegan`, `keto`, `paleo`
- Medical conditions: `diabetes`, `hypertension`, `high_cholesterol`, `thyroid`, `pcos`, `ibs`