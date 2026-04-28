<template>
  <div class="weight-card">
    <div class="label">Ideal Weight Range</div>
    <div class="values-row">
      <div class="ideal-val">
        <span class="val">{{ ideal.ideal_kg }}</span><span class="unit">kg</span>
        <div class="val-lbl">Ideal</div>
      </div>
      <div class="range-info">
        <div class="range-row">
          <span class="range-dot" style="background:#60a5fa"/>
          <span class="range-lbl">Min</span>
          <span class="range-val">{{ ideal.min_kg }} kg</span>
        </div>
        <div class="range-row">
          <span class="range-dot" style="background:#f87171"/>
          <span class="range-lbl">Max</span>
          <span class="range-val">{{ ideal.max_kg }} kg</span>
        </div>
        <div class="range-row">
          <span class="range-dot" style="background:white"/>
          <span class="range-lbl">You</span>
          <span class="range-val">{{ current }} kg</span>
        </div>
      </div>
    </div>

    <div class="status-pill" :class="statusClass">{{ statusText }}</div>

    <!-- Track -->
    <div class="track-wrap">
      <div class="track">
        <div class="range-zone" :style="rangeStyle" />
        <div class="current-pin" :style="{ left: currentPos }" />
      </div>
      <div class="track-labels">
        <span>{{ minBound }} kg</span>
        <span>{{ maxBound }} kg</span>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed, ref, onMounted } from 'vue'

const props = defineProps({ ideal: Object, current: Number })

const minBound = computed(() => props.ideal.min_kg - 12)
const maxBound = computed(() => props.ideal.max_kg + 12)
const totalRange = computed(() => maxBound.value - minBound.value)

const rangeStyle = computed(() => ({
  left:  ((props.ideal.min_kg - minBound.value) / totalRange.value * 100) + '%',
  width: ((props.ideal.max_kg - props.ideal.min_kg) / totalRange.value * 100) + '%',
}))

const currentPos = computed(() => {
  const pct = Math.min(Math.max(
    (props.current - minBound.value) / totalRange.value * 100, 0
  ), 100)
  return pct + '%'
})

const statusText = computed(() => {
  if (props.current < props.ideal.min_kg) return '↓ Below ideal range'
  if (props.current > props.ideal.max_kg) return '↑ Above ideal range'
  return '✓ Within ideal range'
})
const statusClass = computed(() => {
  if (props.current < props.ideal.min_kg) return 'status-blue'
  if (props.current > props.ideal.max_kg) return 'status-red'
  return 'status-green'
})
</script>

<style scoped>
.weight-card {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: 18px; padding: 28px;
  transition: transform 0.2s, border-color 0.2s;
}
.weight-card:hover { transform: translateY(-3px); border-color: var(--border-light); }

.label {
  font-size: 11px; font-weight: 600; text-transform: uppercase;
  letter-spacing: 1.2px; color: var(--muted); margin-bottom: 16px;
}

.values-row { display: flex; align-items: flex-start; gap: 24px; margin-bottom: 16px; }

.ideal-val {
  display: flex; flex-direction: column; gap: 2px; align-items: flex-start;
}
.val {
  font-family: var(--font-display); font-size: 2.6rem; font-weight: 800;
  color: var(--accent2); line-height: 1;
}
.unit { font-size: 14px; color: var(--muted); margin-left: 3px; }
.val-lbl { font-size: 11px; color: var(--muted); text-transform: uppercase; letter-spacing: 1px; }

.range-info { display: flex; flex-direction: column; gap: 8px; }
.range-row { display: flex; align-items: center; gap: 8px; font-size: 13px; }
.range-dot { width: 8px; height: 8px; border-radius: 50%; flex-shrink: 0; }
.range-lbl { color: var(--muted); width: 28px; }
.range-val { font-family: var(--font-display); font-weight: 700; font-size: 13px; }

/* Status pill */
.status-pill {
  display: inline-block; padding: 5px 14px; border-radius: 100px;
  font-size: 12px; font-weight: 600; margin-bottom: 18px;
}
.status-green { background: rgba(52,211,153,0.12); color: #34d399; border: 1px solid rgba(52,211,153,0.25); }
.status-red   { background: rgba(248,113,113,0.12); color: #f87171; border: 1px solid rgba(248,113,113,0.25); }
.status-blue  { background: rgba(96,165,250,0.12);  color: #60a5fa; border: 1px solid rgba(96,165,250,0.25); }

/* Track */
.track-wrap { }
.track {
  position: relative; height: 8px;
  background: var(--border); border-radius: 10px; margin-bottom: 6px;
}
.range-zone {
  position: absolute; top: 0; height: 100%;
  background: linear-gradient(90deg, var(--accent2), var(--accent));
  border-radius: 10px; opacity: 0.6;
}
.current-pin {
  position: absolute; top: -5px;
  width: 18px; height: 18px; border-radius: 50%;
  background: white; border: 3px solid var(--bg);
  transform: translateX(-50%);
  box-shadow: 0 0 10px rgba(255,255,255,0.4);
  transition: left 1.2s cubic-bezier(0.34,1.56,0.64,1);
}
.track-labels {
  display: flex; justify-content: space-between;
  font-size: 10px; color: var(--muted2);
}
</style>
