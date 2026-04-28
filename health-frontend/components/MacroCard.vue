<template>
  <div class="macro-card">
    <div class="card-head">
      <div>
        <div class="label">Macronutrient Breakdown</div>
        <div class="sub">{{ dietLabel }} · {{ calories }} kcal/day</div>
      </div>
      <span class="diet-badge">{{ diet }}</span>
    </div>

    <div class="macro-list">
      <div
        v-for="m in macroItems"
        :key="m.key"
        class="macro-row"
      >
        <div class="macro-info">
          <span class="macro-name">{{ m.label }}</span>
          <span class="macro-pct" :style="{ color: m.color }">{{ (macros.ratio[m.ratioKey] * 100).toFixed(0) }}%</span>
        </div>
        <div class="macro-bar-bg">
          <div
            class="macro-bar-fill"
            :style="{
              width: animated ? (macros.ratio[m.ratioKey] * 100) + '%' : '0%',
              background: m.color
            }"
          />
        </div>
        <span class="macro-g" :style="{ color: m.color }">{{ macros[m.gKey] }}g</span>
      </div>
    </div>

    <!-- Pie-style visual -->
    <div class="macro-visual">
      <div class="pie-seg protein" :style="{ flex: macros.ratio.protein }" />
      <div class="pie-seg carbs"   :style="{ flex: macros.ratio.carbs }" />
      <div class="pie-seg fat"     :style="{ flex: macros.ratio.fat }" />
    </div>
    <div class="pie-legend">
      <span><span class="dot protein-dot"/>Protein</span>
      <span><span class="dot carbs-dot"/>Carbs</span>
      <span><span class="dot fat-dot"/>Fat</span>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'

const props = defineProps({
  macros:   Object,
  diet:     String,
  calories: Number,
})

const animated = ref(false)
onMounted(() => { setTimeout(() => { animated.value = true }, 200) })

const macroItems = [
  { key: 'protein', label: 'Protein', color: '#34d399', ratioKey: 'protein', gKey: 'protein_g' },
  { key: 'carbs',   label: 'Carbs',   color: '#60a5fa', ratioKey: 'carbs',   gKey: 'carbs_g'   },
  { key: 'fat',     label: 'Fat',     color: '#fbbf24', ratioKey: 'fat',     gKey: 'fat_g'     },
]

const dietLabel = computed(() => ({
  balanced: 'Balanced Diet',
  vegan: 'Vegan Diet',
  keto: 'Ketogenic Diet',
  paleo: 'Paleo Diet',
})[props.diet] || props.diet)
</script>

<style scoped>
.macro-card {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: 18px; padding: 28px;
  transition: transform 0.2s, border-color 0.2s;
}
.macro-card:hover { transform: translateY(-3px); border-color: var(--border-light); }

.card-head {
  display: flex; justify-content: space-between; align-items: flex-start;
  margin-bottom: 24px;
}
.label {
  font-size: 11px; font-weight: 600; text-transform: uppercase;
  letter-spacing: 1.2px; color: var(--muted); margin-bottom: 4px;
}
.sub { font-size: 12px; color: var(--muted2); }
.diet-badge {
  background: var(--surface2); border: 1px solid var(--border);
  padding: 4px 10px; border-radius: 100px;
  font-size: 11px; color: var(--muted); text-transform: capitalize;
}

.macro-list { display: flex; flex-direction: column; gap: 14px; margin-bottom: 20px; }
.macro-row  { display: flex; align-items: center; gap: 10px; }
.macro-info { width: 80px; display: flex; flex-direction: column; }
.macro-name { font-size: 12px; color: var(--muted); }
.macro-pct  { font-family: var(--font-display); font-size: 11px; font-weight: 700; }
.macro-bar-bg {
  flex: 1; height: 7px; background: var(--border); border-radius: 10px; overflow: hidden;
}
.macro-bar-fill {
  height: 100%; border-radius: 10px; transition: width 1.3s cubic-bezier(0.4,0,0.2,1);
}
.macro-g {
  width: 44px; text-align: right;
  font-family: var(--font-display); font-weight: 700; font-size: 13px;
}

/* Segmented bar */
.macro-visual {
  display: flex; height: 8px; border-radius: 10px; overflow: hidden; gap: 2px; margin-bottom: 8px;
}
.pie-seg { transition: flex 0.5s ease; }
.protein { background: #34d399; }
.carbs   { background: #60a5fa; }
.fat     { background: #fbbf24; }

.pie-legend {
  display: flex; gap: 16px; font-size: 11px; color: var(--muted);
}
.dot { display: inline-block; width: 8px; height: 8px; border-radius: 50%; margin-right: 4px; }
.protein-dot { background: #34d399; }
.carbs-dot   { background: #60a5fa; }
.fat-dot     { background: #fbbf24; }
</style>
