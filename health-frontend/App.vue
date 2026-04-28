<template>
  <div class="app-shell">
    <!-- Background effects -->
    <div class="bg-grid" aria-hidden="true" />
    <div class="bg-orb orb-green" aria-hidden="true" />
    <div class="bg-orb orb-blue"  aria-hidden="true" />

    <main class="container">
      <AppHeader />

      <Transition name="slide-form" mode="out-in">
        <HealthForm
          v-if="!results"
          :loading="loading"
          :error="error"
          @submit="handleSubmit"
        />
        <ResultsDashboard
          v-else
          :results="results"
          :form="lastForm"
          @reset="reset"
        />
      </Transition>
    </main>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import AppHeader        from './components/AppHeader.vue'
import HealthForm       from './components/HealthForm.vue'
import ResultsDashboard from './components/ResultsDashboard.vue'
import { useHealthApi } from './composables/useHealthApi'

const { results, loading, error, analyze, reset } = useHealthApi()
const lastForm = ref(null)

async function handleSubmit(formData) {
  lastForm.value = { ...formData }
  await analyze(formData)
}
</script>

<style scoped>
.app-shell {
  position: relative;
  min-height: 100vh;
  overflow-x: hidden;
}

/* Background grid */
.bg-grid {
  position: fixed; inset: 0; pointer-events: none; z-index: 0;
  background-image:
    linear-gradient(rgba(0,229,160,0.025) 1px, transparent 1px),
    linear-gradient(90deg, rgba(0,229,160,0.025) 1px, transparent 1px);
  background-size: 52px 52px;
}

/* Ambient orbs */
.bg-orb {
  position: fixed; border-radius: 50%;
  filter: blur(130px); pointer-events: none; z-index: 0;
}
.orb-green {
  width: 700px; height: 700px;
  top: -200px; right: -150px;
  background: radial-gradient(circle, rgba(0,229,160,0.07) 0%, transparent 70%);
}
.orb-blue {
  width: 600px; height: 600px;
  bottom: -150px; left: -150px;
  background: radial-gradient(circle, rgba(14,165,233,0.08) 0%, transparent 70%);
}

/* Main layout */
.container {
  position: relative; z-index: 1;
  max-width: 1140px;
  margin: 0 auto;
  padding: 40px 24px 80px;
}

/* Page transitions */
.slide-form-enter-active,
.slide-form-leave-active { transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1); }
.slide-form-enter-from   { opacity: 0; transform: translateY(20px); }
.slide-form-leave-to     { opacity: 0; transform: translateY(-20px); }
</style>
