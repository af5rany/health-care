<template>
  <div class="metric-card bmi-card">
    <div class="glow-dot" :style="{ background: bmi.color }" />
    <div class="label">Body Mass Index</div>
    <div class="value-row">
      <span class="value" :style="{ color: bmi.color }">{{ bmi.value }}</span>
      <span class="badge" :style="{ background: bmi.color + '22', color: bmi.color }">
        {{ bmi.category }}
      </span>
    </div>

    <!-- Gauge bar -->
    <div class="gauge">
      <div class="gauge-track" />
      <div
        class="gauge-needle"
        :style="{ left: needlePos }"
      />
    </div>
    <div class="gauge-labels">
      <span>Under<br/>weight</span>
      <span>Normal</span>
      <span>Over<br/>weight</span>
      <span>Obese</span>
    </div>
  </div>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'

const props = defineProps({ bmi: Object })

const animatedPos = ref('0%')
const needlePos = computed(() => animatedPos.value)

onMounted(() => {
  setTimeout(() => {
    const pct = Math.min(Math.max(((props.bmi.value - 10) / 30) * 100, 2), 98)
    animatedPos.value = pct + '%'
  }, 200)
})
</script>

<style scoped>
.bmi-card {
  grid-column: span 2;
}
@media (max-width: 560px) {
  .bmi-card { grid-column: span 1; }
}

.metric-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 18px;
  padding: 24px;
  position: relative;
  overflow: hidden;
  transition: transform 0.2s, border-color 0.2s;
}
.metric-card:hover {
  transform: translateY(-3px);
  border-color: var(--border-light);
}

.glow-dot {
  position: absolute;
  top: 0; right: 0;
  width: 100px; height: 100px;
  border-radius: 50%;
  filter: blur(50px);
  opacity: 0.15;
}

.label {
  font-size: 11px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 1.2px;
  color: var(--muted);
  margin-bottom: 10px;
}

.value-row {
  display: flex;
  align-items: baseline;
  gap: 12px;
  margin-bottom: 16px;
}

.value {
  font-family: var(--font-display);
  font-size: 2.6rem;
  font-weight: 800;
  line-height: 1;
}

.badge {
  font-size: 12px;
  font-weight: 700;
  padding: 4px 12px;
  border-radius: 100px;
}

/* Gauge */
.gauge {
  position: relative;
  height: 10px;
  border-radius: 10px;
  background: linear-gradient(90deg, #60a5fa 0%, #34d399 28%, #fbbf24 60%, #f87171 100%);
  margin-bottom: 8px;
}

.gauge-needle {
  position: absolute;
  top: -5px;
  width: 4px;
  height: 20px;
  background: white;
  border-radius: 2px;
  box-shadow: 0 0 10px rgba(255,255,255,0.6);
  transform: translateX(-50%);
  transition: left 1.4s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.gauge-labels {
  display: flex;
  justify-content: space-between;
  font-size: 10px;
  color: var(--muted);
  line-height: 1.3;
  margin-top: 4px;
}
</style>
