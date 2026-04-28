<template>
  <div class="reco-card">
    <div class="reco-icon">{{ icon }}</div>
    <div class="reco-body">
      <h4>{{ title }}</h4>
      <p>{{ text }}</p>
    </div>
  </div>
</template>

<script setup>
defineProps({ icon: String, title: String, text: String })
</script>

<style scoped>
.reco-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 20px;
  display: flex;
  gap: 16px;
  align-items: flex-start;
  transition: transform 0.2s, border-color 0.2s;
}
.reco-card:hover {
  transform: translateY(-3px);
  border-color: rgba(0,229,160,0.25);
  background: var(--surface2);
}

.reco-icon {
  font-size: 1.6rem;
  width: 48px; height: 48px; flex-shrink: 0;
  background: var(--surface2);
  border: 1px solid var(--border);
  border-radius: 12px;
  display: flex; align-items: center; justify-content: center;
}

.reco-body {}
.reco-body h4 {
  font-family: var(--font-display);
  font-size: 0.9rem; font-weight: 700;
  margin-bottom: 6px;
}
.reco-body p {
  font-size: 13px;
  color: var(--muted);
  line-height: 1.6;
}
</style>
