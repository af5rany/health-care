<template>
  <div class="metric-card">
    <div class="label">Metabolic Age</div>
    <div class="value" :style="{ color: isYounger ? 'var(--accent)' : 'var(--danger)' }">
      {{ age }}<span class="unit">yrs</span>
    </div>
    <div class="compare">
      <span class="real-age">Real age: {{ realAge }}</span>
      <span class="verdict" :class="isYounger ? 'good' : 'warn'">
        {{ isYounger ? `🌟 ${diff} yrs younger!` : isEqual ? 'On par' : `⚠️ ${diff} yrs older` }}
      </span>
    </div>
    <div class="meter">
      <div class="meter-fill" :style="{ width: meterWidth, background: isYounger ? 'var(--accent)' : 'var(--danger)' }" />
    </div>
  </div>
</template>

<script setup>
import { computed, ref, onMounted } from 'vue'

const props = defineProps({ age: Number, realAge: Number })

const isYounger = computed(() => props.age < props.realAge)
const isEqual   = computed(() => props.age === props.realAge)
const diff      = computed(() => Math.abs(props.age - props.realAge))

const meterWidth = ref('0%')
onMounted(() => {
  setTimeout(() => {
    const pct = Math.min((props.age / 80) * 100, 100)
    meterWidth.value = pct + '%'
  }, 300)
})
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
.compare {
  display: flex; flex-direction: column; gap: 4px;
  margin-top: 8px; margin-bottom: 14px;
}
.real-age { font-size: 12px; color: var(--muted); }
.verdict  { font-size: 13px; font-weight: 600; }
.verdict.good { color: var(--accent); }
.verdict.warn { color: var(--danger); }
.meter {
  height: 5px; background: var(--border); border-radius: 10px; overflow: hidden;
}
.meter-fill {
  height: 100%; border-radius: 10px; transition: width 1.3s ease;
}
</style>
