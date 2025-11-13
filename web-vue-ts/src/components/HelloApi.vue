<script setup lang="ts">
import { ref } from 'vue'

const name = ref('Junie')
const loading = ref(false)
const error = ref<string | null>(null)
const result = ref<any>(null)

const API_BASE = import.meta.env.VITE_API_BASE || 'http://127.0.0.1:5000'

async function callApi() {
  loading.value = true
  error.value = null
  result.value = null
  try {
    const url = `${API_BASE}/api/hello?name=${encodeURIComponent(name.value)}`
    const res = await fetch(url)
    if (!res.ok) throw new Error(`HTTP ${res.status}`)
    result.value = await res.json()
  } catch (e: any) {
    error.value = e?.message ?? String(e)
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="hello-api">
    <h2>Call Python API</h2>
    <label>
      Name:
      <input v-model="name" placeholder="Your name" />
    </label>
    <button @click="callApi" :disabled="loading">{{ loading ? 'Loading…' : 'Call /api/hello' }}</button>

    <p v-if="error" class="error">Error: {{ error }}</p>

    <pre v-if="result" class="result">{{ result }}</pre>

    <p class="hint">Using API base: <code>{{ API_BASE }}</code></p>
  </div>
</template>

<style scoped>
.hello-api { padding: 1rem; border: 1px solid #ddd; border-radius: 8px; }
label { margin-right: 0.5rem; }
input { margin-left: 0.25rem; }
button { margin-left: 0.5rem; }
.error { color: #b00020; }
.result { background: #f8f8f8; padding: 0.5rem; border-radius: 4px; }
.hint { color: #666; font-size: 0.9rem; }
</style>
