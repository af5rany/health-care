<template>
  <section class="form-card fade-up">
    <div class="form-header">
      <h2>📋 Your Health Profile</h2>
      <p>All fields marked * are required</p>
    </div>

    <!-- Step tabs -->
    <div class="steps">
      <button
        v-for="(s, i) in steps"
        :key="i"
        class="step-tab"
        :class="{ active: currentStep === i, done: i < currentStep }"
        @click="goToStep(i)"
        type="button"
      >
        <span class="step-num">{{ i < currentStep ? '✓' : i + 1 }}</span>
        {{ s.label }}
      </button>
    </div>

    <form @submit.prevent="handleSubmit" novalidate>
      <!-- STEP 0: Body Measurements -->
      <Transition name="step" mode="out-in">
        <div v-if="currentStep === 0" key="step0" class="step-content">
          <div class="field-grid">
            <FormField label="Weight *" hint="in kilograms">
              <input
                v-model.number="form.weight_kg"
                type="number" min="20" max="400" step="0.1"
                placeholder="e.g. 75"
                :class="{ invalid: touched.weight_kg && !form.weight_kg }"
                @blur="touch('weight_kg')"
              />
            </FormField>

            <FormField label="Height *" hint="in centimeters">
              <input
                v-model.number="form.height_cm"
                type="number" min="100" max="250" step="1"
                placeholder="e.g. 175"
                :class="{ invalid: touched.height_cm && !form.height_cm }"
                @blur="touch('height_cm')"
              />
            </FormField>

            <FormField label="Age *" hint="years">
              <input
                v-model.number="form.age"
                type="number" min="10" max="100"
                placeholder="e.g. 28"
                :class="{ invalid: touched.age && !form.age }"
                @blur="touch('age')"
              />
            </FormField>

            <FormField label="Gender *">
              <div class="toggle-group">
                <button
                  v-for="g in genders"
                  :key="g.val"
                  type="button"
                  class="toggle-btn"
                  :class="{ active: form.gender === g.val }"
                  @click="form.gender = g.val"
                >
                  {{ g.icon }} {{ g.label }}
                </button>
              </div>
            </FormField>
          </div>
        </div>

        <!-- STEP 1: Lifestyle -->
        <div v-else-if="currentStep === 1" key="step1" class="step-content">
          <FormField label="Activity Level *" hint="How often do you exercise?">
            <div class="radio-cards">
              <label
                v-for="a in activityLevels"
                :key="a.val"
                class="radio-card"
                :class="{ active: form.activity_level === a.val }"
              >
                <input type="radio" v-model="form.activity_level" :value="a.val" hidden />
                <span class="radio-icon">{{ a.icon }}</span>
                <span class="radio-label">{{ a.label }}</span>
                <span class="radio-desc">{{ a.desc }}</span>
              </label>
            </div>
          </FormField>

          <FormField label="Your Goal *" hint="What are you working towards?">
            <div class="goal-cards">
              <label
                v-for="g in goals"
                :key="g.val"
                class="goal-card"
                :class="{ active: form.goal === g.val }"
              >
                <input type="radio" v-model="form.goal" :value="g.val" hidden />
                <span class="goal-icon">{{ g.icon }}</span>
                <strong>{{ g.label }}</strong>
                <span class="goal-note">{{ g.note }}</span>
              </label>
            </div>
          </FormField>
        </div>

        <!-- STEP 2: Diet & Health -->
        <div v-else-if="currentStep === 2" key="step2" class="step-content">
          <FormField label="Dietary Preference" hint="We'll adjust macros accordingly">
            <div class="diet-cards">
              <label
                v-for="d in diets"
                :key="d.val"
                class="diet-card"
                :class="{ active: form.dietary_preference === d.val }"
              >
                <input type="radio" v-model="form.dietary_preference" :value="d.val" hidden />
                <span class="diet-icon">{{ d.icon }}</span>
                <strong>{{ d.label }}</strong>
              </label>
            </div>
          </FormField>

          <FormField label="Medical Conditions" hint="Optional — helps personalize recommendations">
            <div class="chips">
              <button
                v-for="c in conditions"
                :key="c.val"
                type="button"
                class="chip"
                :class="{ active: form.medical_conditions.includes(c.val) }"
                @click="toggleCondition(c.val)"
              >
                {{ c.icon }} {{ c.label }}
              </button>
            </div>
          </FormField>
        </div>
      </Transition>

      <!-- Navigation -->
      <div class="form-nav">
        <button
          v-if="currentStep > 0"
          type="button"
          class="btn-back"
          @click="currentStep--"
        >
          ← Back
        </button>
        <div class="spacer" />
        <button
          v-if="currentStep < steps.length - 1"
          type="button"
          class="btn-next"
          :disabled="!stepValid"
          @click="nextStep"
        >
          Continue →
        </button>
        <button
          v-else
          type="submit"
          class="btn-submit"
          :disabled="!isValid || loading"
        >
          <span v-if="loading" class="spinner" />
          <span>{{ loading ? 'Analyzing…' : '⚡ Analyze My Health' }}</span>
        </button>
      </div>

      <p v-if="error" class="error-msg">⚠️ {{ error }}</p>
    </form>
  </section>
</template>

<script setup>
import { ref, computed, reactive } from 'vue'
import FormField from './FormField.vue'

const emit = defineEmits(['submit'])
const props = defineProps({
  loading: Boolean,
  error: String,
})

const currentStep = ref(0)

const steps = [
  { label: 'Body Stats' },
  { label: 'Lifestyle' },
  { label: 'Diet & Health' },
]

const form = reactive({
  weight_kg: null,
  height_cm: null,
  age: null,
  gender: 'male',
  activity_level: 'moderate',
  goal: 'maintain',
  dietary_preference: 'balanced',
  medical_conditions: [],
})

const touched = reactive({})
const touch = (field) => { touched[field] = true }

const genders       = [
  { val: 'male',   label: 'Male',   icon: '♂' },
  { val: 'female', label: 'Female', icon: '♀' },
]
const activityLevels = [
  { val: 'sedentary',  icon: '🪑', label: 'Sedentary',  desc: 'Desk job, no exercise' },
  { val: 'light',      icon: '🚶', label: 'Light',       desc: '1–3 days/week' },
  { val: 'moderate',   icon: '🚴', label: 'Moderate',    desc: '3–5 days/week' },
  { val: 'active',     icon: '🏋️', label: 'Active',      desc: '6–7 days/week' },
  { val: 'very_active',icon: '🔥', label: 'Very Active', desc: 'Athlete / physical job' },
]
const goals = [
  { val: 'lose',     icon: '⚖️', label: 'Lose Weight', note: '−500 kcal/day deficit' },
  { val: 'maintain', icon: '⚡', label: 'Maintain',     note: 'Stay at current weight' },
  { val: 'gain',     icon: '💪', label: 'Gain Muscle',  note: '+300 kcal/day surplus' },
]
const diets = [
  { val: 'balanced', icon: '🍱', label: 'Balanced' },
  { val: 'vegan',    icon: '🌱', label: 'Vegan' },
  { val: 'keto',     icon: '🥑', label: 'Keto' },
  { val: 'paleo',    icon: '🥩', label: 'Paleo' },
]
const conditions = [
  { val: 'diabetes',         label: 'Diabetes',         icon: '🩸' },
  { val: 'hypertension',     label: 'Hypertension',     icon: '❤️' },
  { val: 'high_cholesterol', label: 'High Cholesterol',  icon: '⚠️' },
  { val: 'thyroid',          label: 'Thyroid',           icon: '🦋' },
  { val: 'pcos',             label: 'PCOS',              icon: '🔄' },
  { val: 'ibs',              label: 'IBS / Gut Issues',  icon: '🌀' },
]

const toggleCondition = (val) => {
  const idx = form.medical_conditions.indexOf(val)
  if (idx === -1) form.medical_conditions.push(val)
  else form.medical_conditions.splice(idx, 1)
}

const stepValid = computed(() => {
  if (currentStep.value === 0)
    return form.weight_kg > 0 && form.height_cm > 0 && form.age > 0
  return true
})

const isValid = computed(() =>
  form.weight_kg > 0 && form.height_cm > 0 && form.age > 0
)

function nextStep() {
  if (stepValid.value) currentStep.value++
}

function goToStep(i) {
  if (i < currentStep.value) currentStep.value = i
}

function handleSubmit() {
  if (!isValid.value) return
  emit('submit', { ...form })
}
</script>

<style scoped>
.form-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 24px;
  padding: 40px;
  box-shadow: var(--shadow);
}

.form-header {
  margin-bottom: 28px;
}
.form-header h2 {
  font-family: var(--font-display);
  font-size: 1.3rem;
  font-weight: 700;
  margin-bottom: 4px;
}
.form-header p {
  color: var(--muted);
  font-size: 13px;
}

/* Steps */
.steps {
  display: flex;
  gap: 8px;
  margin-bottom: 32px;
  border-bottom: 1px solid var(--border);
  padding-bottom: 0;
}
.step-tab {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 10px 16px 12px;
  border: none;
  background: none;
  color: var(--muted);
  font-family: var(--font-body);
  font-size: 13px;
  font-weight: 500;
  cursor: pointer;
  border-bottom: 2px solid transparent;
  margin-bottom: -1px;
  transition: all 0.2s;
}
.step-tab.active {
  color: var(--accent);
  border-bottom-color: var(--accent);
}
.step-tab.done {
  color: var(--text);
  cursor: pointer;
}
.step-num {
  width: 22px; height: 22px;
  border-radius: 50%;
  background: var(--surface2);
  border: 1px solid var(--border);
  display: inline-flex; align-items: center; justify-content: center;
  font-size: 11px; font-weight: 700;
}
.step-tab.active .step-num {
  background: var(--accent-dim);
  border-color: var(--accent);
  color: var(--accent);
}
.step-tab.done .step-num {
  background: rgba(0,229,160,0.15);
  border-color: var(--accent);
  color: var(--accent);
}

/* Step content */
.step-content { min-height: 280px; }

/* Field grid */
.field-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
  gap: 20px;
}

/* Toggle group (gender) */
.toggle-group {
  display: flex;
  gap: 10px;
}
.toggle-btn {
  flex: 1;
  padding: 11px;
  background: var(--surface2);
  border: 1px solid var(--border);
  border-radius: 10px;
  color: var(--muted);
  font-family: var(--font-body);
  font-size: 14px;
  cursor: pointer;
  transition: all 0.2s;
}
.toggle-btn.active {
  background: var(--accent-dim);
  border-color: var(--accent);
  color: var(--accent);
}

/* Radio cards (activity) */
.radio-cards {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));
  gap: 10px;
  margin-top: 6px;
}
.radio-card {
  background: var(--surface2);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 14px;
  cursor: pointer;
  display: flex; flex-direction: column; gap: 4px;
  transition: all 0.2s;
}
.radio-card:hover { border-color: var(--border-light); }
.radio-card.active {
  background: var(--accent-dim);
  border-color: var(--accent);
}
.radio-icon { font-size: 1.4rem; }
.radio-label { font-weight: 600; font-size: 13px; }
.radio-desc  { font-size: 11px; color: var(--muted); }
.radio-card.active .radio-label { color: var(--accent); }

/* Goal cards */
.goal-cards {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 12px;
  margin-top: 6px;
}
@media (max-width: 500px) { .goal-cards { grid-template-columns: 1fr; } }

.goal-card {
  background: var(--surface2);
  border: 1px solid var(--border);
  border-radius: 14px;
  padding: 20px 16px;
  cursor: pointer;
  display: flex; flex-direction: column; align-items: center; gap: 6px; text-align: center;
  transition: all 0.2s;
}
.goal-card:hover { border-color: var(--border-light); transform: translateY(-2px); }
.goal-card.active {
  background: var(--accent-dim);
  border-color: var(--accent);
}
.goal-icon { font-size: 1.8rem; }
.goal-card strong { font-family: var(--font-display); font-size: 14px; font-weight: 700; }
.goal-note { font-size: 11px; color: var(--muted); }
.goal-card.active strong { color: var(--accent); }

/* Diet cards */
.diet-cards {
  display: flex; flex-wrap: wrap; gap: 10px;
  margin-top: 6px;
}
.diet-card {
  background: var(--surface2);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 12px 20px;
  cursor: pointer;
  display: flex; align-items: center; gap: 8px;
  transition: all 0.2s;
}
.diet-card:hover { border-color: var(--border-light); }
.diet-card.active {
  background: var(--accent-dim);
  border-color: var(--accent);
  color: var(--accent);
}
.diet-icon { font-size: 1.2rem; }
.diet-card strong { font-size: 14px; font-weight: 600; }

/* Chips */
.chips {
  display: flex; flex-wrap: wrap; gap: 8px;
  margin-top: 6px;
}
.chip {
  padding: 8px 14px;
  background: var(--surface2);
  border: 1px solid var(--border);
  border-radius: 100px;
  color: var(--text);
  font-family: var(--font-body);
  font-size: 13px;
  cursor: pointer;
  transition: all 0.2s;
}
.chip:hover { border-color: var(--border-light); }
.chip.active {
  background: var(--accent-dim);
  border-color: var(--accent);
  color: var(--accent);
}

/* Navigation */
.form-nav {
  display: flex;
  align-items: center;
  margin-top: 32px;
  gap: 12px;
}
.spacer { flex: 1; }

.btn-back {
  padding: 12px 20px;
  background: transparent;
  border: 1px solid var(--border);
  border-radius: 10px;
  color: var(--muted);
  font-family: var(--font-body);
  font-size: 14px;
  cursor: pointer;
  transition: all 0.2s;
}
.btn-back:hover { border-color: var(--border-light); color: var(--text); }

.btn-next {
  padding: 13px 28px;
  background: var(--surface2);
  border: 1px solid var(--border-light);
  border-radius: 10px;
  color: var(--text);
  font-family: var(--font-display);
  font-size: 14px; font-weight: 600;
  cursor: pointer;
  transition: all 0.2s;
}
.btn-next:hover:not(:disabled) {
  background: var(--surface3);
  border-color: var(--accent);
  color: var(--accent);
}
.btn-next:disabled { opacity: 0.4; cursor: not-allowed; }

.btn-submit {
  display: flex; align-items: center; gap: 10px;
  padding: 14px 36px;
  background: linear-gradient(135deg, var(--accent) 0%, #00c48c 100%);
  border: none; border-radius: 12px;
  color: #000;
  font-family: var(--font-display);
  font-size: 15px; font-weight: 700;
  cursor: pointer;
  transition: transform 0.2s, box-shadow 0.2s;
  animation: pulse-glow 2.5s ease-in-out infinite;
}
.btn-submit:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 10px 40px rgba(0,229,160,0.35);
}
.btn-submit:disabled { opacity: 0.5; cursor: not-allowed; animation: none; }

.spinner {
  width: 16px; height: 16px;
  border: 2px solid rgba(0,0,0,0.3);
  border-top-color: #000;
  border-radius: 50%;
  animation: spin 0.7s linear infinite;
}

.error-msg {
  margin-top: 16px;
  color: var(--danger);
  font-size: 13px;
  padding: 10px 14px;
  background: rgba(248,113,113,0.08);
  border: 1px solid rgba(248,113,113,0.2);
  border-radius: 8px;
}

/* Input styles (global within form) */
input[type="number"] {
  width: 100%;
  background: var(--surface2);
  border: 1px solid var(--border);
  color: var(--text);
  font-family: var(--font-body);
  font-size: 1rem;
  padding: 12px 16px;
  border-radius: 10px;
  outline: none;
  transition: border-color 0.2s, box-shadow 0.2s;
}
input[type="number"]:focus {
  border-color: var(--accent);
  box-shadow: 0 0 0 3px rgba(0,229,160,0.1);
}
input.invalid {
  border-color: var(--danger);
}
input[type="number"]::-webkit-outer-spin-button,
input[type="number"]::-webkit-inner-spin-button { -webkit-appearance: none; }

/* Step transition */
.step-enter-active, .step-leave-active {
  transition: all 0.3s ease;
}
.step-enter-from { opacity: 0; transform: translateX(20px); }
.step-leave-to   { opacity: 0; transform: translateX(-20px); }
</style>
