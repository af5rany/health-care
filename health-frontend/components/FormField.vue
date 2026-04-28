<template>
  <div class="form-field">
    <label class="field-label">
      {{ label }}
      <span v-if="hint" class="field-hint">— {{ hint }}</span>
    </label>
    <slot />
  </div>
</template>

<script setup>
defineProps({
  label: String,
  hint:  String,
})
</script>

<style scoped>
.form-field {
  display: flex;
  flex-direction: column;
  gap: 8px;
}
.field-label {
  font-size: 11px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 1px;
  color: var(--muted);
}
.field-hint {
  font-size: 10px;
  font-weight: 400;
  text-transform: none;
  letter-spacing: 0;
  color: var(--muted2);
}
</style>
