<template>
  <div class="metric-card">
    <div class="label">Daily Water Intake</div>
    <div class="value" style="color:#38bdf8">{{ liters }}<span class="unit">L</span></div>
    <div class="glasses">≈ {{ glasses }} glasses / day</div>
    <div class="drops">
      <span
        v-for="i in totalDrops"
        :key="i"
        class="drop"
        :class="{ filled: i <= filledDrops }"
      >💧</span>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({ liters: Number })

const glasses    = computed(() => Math.round(props.liters * 4))
const totalDrops = 8
const filledDrops = computed(() => Math.round((props.liters / 3) * totalDrops))
</script>

<style scoped>
.metric-card {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: 18px; padding: 24px;
  transition: transform 0.2s, border-color 0.2s;
}
.metric-card:hover { transform: translateY(-3px); border-color: var(--border-light); }
.label {
  font-size: 11px; font-weight: 600; text-transform: uppercase;
  letter-spacing: 1.2px; color: var(--muted); margin-bottom: 8px;
}
.value {
  font-family: var(--font-display); font-size: 2.4rem; font-weight: 800; line-height: 1;
}
.unit { font-size: 14px; color: var(--muted); margin-left: 3px; font-weight: 400; }
.glasses { font-size: 12px; color: var(--muted); margin-top: 6px; margin-bottom: 14px; }
.drops { display: flex; flex-wrap: wrap; gap: 4px; }
.drop { font-size: 1rem; opacity: 0.18; transition: opacity 0.3s; }
.drop.filled { opacity: 1; }
</style>
