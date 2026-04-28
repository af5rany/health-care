<template>
  <div class="dashboard fade-up">
    <div class="dash-header">
      <div>
        <h2>Your Health Report</h2>
        <p>Based on your profile — {{ form.age }}y, {{ form.weight_kg }}kg, {{ form.height_cm }}cm</p>
      </div>
      <button class="btn-reset" @click="$emit('reset')">↩ Recalculate</button>
    </div>

    <!-- Section: Core Metrics -->
    <SectionTitle title="Core Metrics" />
    <div class="metrics-grid">
      <BmiCard       :bmi="results.bmi" />
      <BodyFatCard   :value="results.body_fat_pct" :gender="form.gender" />
      <CalorieCard   :bmr="results.bmr" :tdee="results.tdee" :target="results.target_calories" :goal="form.goal" />
      <WaterCard     :liters="results.water_liters" />
      <MetabolicAge  :age="results.metabolic_age" :real-age="form.age" />
    </div>

    <!-- Section: Nutrition -->
    <SectionTitle title="Nutrition Plan" />
    <div class="nutrition-grid">
      <MacroCard  :macros="results.macros" :diet="form.dietary_preference" :calories="results.target_calories" />
      <WeightCard :ideal="results.ideal_weight" :current="form.weight_kg" />
    </div>

    <!-- Section: Recommendations -->
    <SectionTitle title="Personalized Recommendations" />
    <div class="reco-grid">
      <RecoCard
        v-for="r in results.recommendations"
        :key="r.title"
        :icon="r.icon"
        :title="r.title"
        :text="r.text"
      />
    </div>

    <button class="btn-reset-bottom" @click="$emit('reset')">↩ Recalculate with new data</button>
  </div>
</template>

<script setup>
import SectionTitle from './SectionTitle.vue'
import BmiCard      from './cards/BmiCard.vue'
import BodyFatCard  from './cards/BodyFatCard.vue'
import CalorieCard  from './cards/CalorieCard.vue'
import WaterCard    from './cards/WaterCard.vue'
import MetabolicAge from './cards/MetabolicAge.vue'
import MacroCard    from './cards/MacroCard.vue'
import WeightCard   from './cards/WeightCard.vue'
import RecoCard     from './cards/RecoCard.vue'

defineProps({
  results: Object,
  form:    Object,
})
defineEmits(['reset'])
</script>

<style scoped>
.dashboard { }

.dash-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 36px;
  flex-wrap: wrap;
  gap: 16px;
}
.dash-header h2 {
  font-family: var(--font-display);
  font-size: 1.5rem;
  font-weight: 800;
}
.dash-header p {
  color: var(--muted);
  font-size: 13px;
  margin-top: 4px;
}

.btn-reset {
  padding: 10px 20px;
  background: transparent;
  border: 1px solid var(--border);
  border-radius: 10px;
  color: var(--muted);
  font-family: var(--font-body);
  font-size: 13px;
  cursor: pointer;
  transition: all 0.2s;
}
.btn-reset:hover {
  border-color: var(--accent);
  color: var(--accent);
}

.metrics-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
  gap: 16px;
}

.nutrition-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
}
@media (max-width: 700px) {
  .nutrition-grid { grid-template-columns: 1fr; }
}

.reco-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 14px;
}

.btn-reset-bottom {
  display: block;
  margin: 48px auto 0;
  padding: 12px 32px;
  background: transparent;
  border: 1px solid var(--border);
  border-radius: 10px;
  color: var(--muted);
  font-family: var(--font-body);
  font-size: 14px;
  cursor: pointer;
  transition: all 0.2s;
}
.btn-reset-bottom:hover {
  border-color: var(--accent);
  color: var(--accent);
}
</style>
