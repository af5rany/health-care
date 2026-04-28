<template>
  <div class="section-title">
    <span>{{ title }}</span>
  </div>
</template>

<script setup>
defineProps({ title: String })
</script>

<style scoped>
.section-title {
  display: flex;
  align-items: center;
  gap: 14px;
  margin: 40px 0 16px;
  font-family: var(--font-display);
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 2.5px;
  text-transform: uppercase;
  color: var(--muted);
}
.section-title::after {
  content: '';
  flex: 1;
  height: 1px;
  background: var(--border);
}
</style>
