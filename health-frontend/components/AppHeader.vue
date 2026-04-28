<template>
  <header class="header fade-down">
    <div class="badge">
      <span class="pulse-dot" />
      AI-Powered Health Analytics
    </div>
    <h1 class="headline">
      Know Your Body.<br />
      <span class="gradient-text">Fuel It Right.</span>
    </h1>
    <p class="sub">
      Enter your stats — get a complete metabolic profile, macro plan, and personalized health insights.
    </p>
  </header>
</template>

<script setup>
// purely presentational — no logic needed
</script>

<style scoped>
.header {
  text-align: center;
  margin-bottom: 56px;
}

.badge {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  background: var(--accent-dim);
  border: 1px solid rgba(0, 229, 160, 0.25);
  color: var(--accent);
  font-family: var(--font-display);
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 2px;
  text-transform: uppercase;
  padding: 7px 16px;
  border-radius: 100px;
  margin-bottom: 24px;
}

.pulse-dot {
  display: inline-block;
  width: 7px; height: 7px;
  border-radius: 50%;
  background: var(--accent);
  animation: pulse-glow 2s ease-in-out infinite;
}

.headline {
  font-family: var(--font-display);
  font-size: clamp(2.2rem, 5.5vw, 4rem);
  font-weight: 800;
  line-height: 1.08;
  letter-spacing: -1.5px;
  color: var(--text);
  margin-bottom: 16px;
}

.gradient-text {
  background: linear-gradient(135deg, var(--accent) 0%, #00c48c 50%, var(--accent2) 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.sub {
  color: var(--muted);
  font-size: 1.05rem;
  font-weight: 300;
  max-width: 500px;
  margin: 0 auto;
  line-height: 1.6;
}
</style>
