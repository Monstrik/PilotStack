<script setup lang="ts">
import HelloApi from './components/HelloApi.vue'
</script>

<template>
  <main>
    <h1>Polyglot Demo: Vue + TypeScript + Python + Terraform</h1>
    <p>Use the widget below to call the Flask API.</p>
    <HelloApi />
  </main>
</template>

<style scoped>
main { font-family: system-ui, -apple-system, Segoe UI, Roboto, Helvetica, Arial, "Apple Color Emoji", "Segoe UI Emoji"; padding: 2rem; }
h1 { margin-top: 0; }
</style>
