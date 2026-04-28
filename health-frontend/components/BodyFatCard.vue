<template>
  <div class="metric-card">
    <div class="label">Body Fat %</div>
    <div class="value">{{ value }}<span class="unit">%</span></div>
    <div class="sub-label">{{ category }}</div>
    <div class="fat-bar-wrap">
      <div class="fat-bar">
        <div class="fat-fill" :style="{ width: barWidth, background: barColor }" />
        <div class="fat-marker" :style="{ left: barWidth }" />
      </div>
      <div class="fat-range">
        <span>Essential</span><span>Athletic</span><span>Average</span><span>High</span>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'

const props = defineProps({ value: Number, gender: String })

const barWidth = ref('0%')

const category = computed(() => {
  const bf = props.value
  if (props.gender === 'male') {
    if (bf < 6) return 'Essential fat'
    if (bf < 14) return '🏅 Athletic'
    if (bf < 18) return '✅ Fit'
    if (bf < 25) return 'Average'
    return '⚠️ Above average'
  } else {
    if (bf < 14) return 'Essential fat'
    if (bf < 21) return '🏅 Athletic'
    if (bf < 25) return '✅ Fit'
    if (bf < 32) return 'Average'
    return '⚠️ Above average'
  }
})

const barColor = computed(() => {
  const bf = props.value
  if (bf < 18) return '#34d399'
  if (bf < 25) return '#fbbf24'
  return '#f87171'
})

onMounted(() => {
  setTimeout(() => {
    const max = props.gender === 'male' ? 40 : 50
    barWidth.value = Math.min((props.value / max) * 100, 100) + '%'
  }, 300)
})
</script>

<style scoped>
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
  letter-spacing: 1.2px; color: var(--muted); margin-bottom: 8px;
}
.value {
  font-family: var(--font-display); font-size: 2.4rem; font-weight: 800;
  color: var(--accent); line-height: 1;
}
.unit { font-size: 14px; color: var(--muted); margin-left: 3px; font-weight: 400; }
.sub-label { font-size: 12px; color: var(--muted); margin-top: 6px; margin-bottom: 14px; }

.fat-bar-wrap { }
.fat-bar {
  position: relative; height: 6px; background: var(--border);
  border-radius: 10px; overflow: visible; margin-bottom: 6px;
}
.fat-fill {
  height: 100%; border-radius: 10px;
  transition: width 1.3s ease;
}
.fat-marker {
  position: absolute; top: -4px; width: 14px; height: 14px;
  border-radius: 50%; background: white; border: 2px solid var(--bg);
  transform: translateX(-50%);
  transition: left 1.3s ease;
  box-shadow: 0 0 8px rgba(255,255,255,0.3);
}
.fat-range {
  display: flex; justify-content: space-between;
  font-size: 9px; color: var(--muted2); letter-spacing: 0.3px;
}
</style>
