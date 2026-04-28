<template>
  <div class="metric-card calorie-card">
    <div class="label">Daily Calories</div>
    <div class="ring-row">
      <div class="ring-wrap">
        <svg width="88" height="88" viewBox="0 0 88 88">
          <circle cx="44" cy="44" r="36" fill="none" stroke="var(--border)" stroke-width="7"/>
          <circle
            cx="44" cy="44" r="36"
            fill="none"
            stroke="var(--accent)"
            stroke-width="7"
            stroke-linecap="round"
            :stroke-dasharray="`${arc} 226`"
            transform="rotate(-90 44 44)"
            style="transition: stroke-dasharray 1.4s ease"
          />
        </svg>
        <div class="ring-center">
          <span class="ring-num">{{ target }}</span>
          <span class="ring-unit">kcal</span>
        </div>
      </div>

      <div class="calorie-details">
        <div class="detail-row">
          <span class="dot" style="background:#60a5fa" />
          <span class="detail-lbl">BMR</span>
          <span class="detail-val">{{ bmr }}</span>
        </div>
        <div class="detail-row">
          <span class="dot" style="background:#fbbf24" />
          <span class="detail-lbl">TDEE</span>
          <span class="detail-val">{{ tdee }}</span>
        </div>
        <div class="detail-row">
          <span class="dot" style="background:var(--accent)" />
          <span class="detail-lbl">Target</span>
          <span class="detail-val accent">{{ target }}</span>
        </div>
        <div class="goal-pill">{{ goalLabel }}</div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'

const props = defineProps({
  bmr: Number, tdee: Number, target: Number, goal: String
})

const arc = ref(0)
onMounted(() => {
  setTimeout(() => {
    arc.value = Math.min((props.target / 3800) * 226, 226)
  }, 200)
})

const goalLabel = computed(() => ({
  lose:     '−500 kcal deficit',
  maintain: 'Maintenance',
  gain:     '+300 kcal surplus',
})[props.goal])
</script>

<style scoped>
.calorie-card {
  grid-column: span 2;
}
@media (max-width: 560px) { .calorie-card { grid-column: span 1; } }

.metric-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 18px;
  padding: 24px;
  transition: transform 0.2s, border-color 0.2s;
}
.metric-card:hover { transform: translateY(-3px); border-color: var(--border-light); }

.label {
  font-size: 11px; font-weight: 600; text-transform: uppercase;
  letter-spacing: 1.2px; color: var(--muted); margin-bottom: 16px;
}

.ring-row {
  display: flex; align-items: center; gap: 24px; flex-wrap: wrap;
}

.ring-wrap {
  position: relative;
  display: inline-flex; align-items: center; justify-content: center;
  flex-shrink: 0;
}
.ring-center {
  position: absolute;
  display: flex; flex-direction: column; align-items: center; line-height: 1;
}
.ring-num {
  font-family: var(--font-display); font-size: 1.25rem; font-weight: 800; color: var(--accent);
}
.ring-unit { font-size: 9px; color: var(--muted); text-transform: uppercase; letter-spacing: 0.5px; }

.calorie-details { flex: 1; display: flex; flex-direction: column; gap: 8px; }
.detail-row {
  display: flex; align-items: center; gap: 8px; font-size: 13px;
}
.dot { width: 8px; height: 8px; border-radius: 50%; flex-shrink: 0; }
.detail-lbl { color: var(--muted); flex: 1; }
.detail-val { font-family: var(--font-display); font-weight: 700; font-size: 14px; }
.detail-val.accent { color: var(--accent); }

.goal-pill {
  margin-top: 4px;
  display: inline-block;
  padding: 4px 10px;
  background: var(--accent-dim);
  border: 1px solid rgba(0,229,160,0.2);
  border-radius: 100px;
  font-size: 11px; font-weight: 600;
  color: var(--accent);
}
</style>
