import { ref } from 'vue'
import axios from 'axios'

const API_BASE = '/api'

export function useHealthApi() {
  const results  = ref(null)
  const loading  = ref(false)
  const error    = ref('')

  async function analyze(formData) {
    loading.value = true
    error.value   = ''
    results.value = null

    try {
      const { data } = await axios.post(`${API_BASE}/analyze`, formData)
      results.value = data
    } catch (e) {
      error.value =
        e.response?.data?.detail ||
        'Could not reach the backend. Make sure the Python server is running on port 8000.'
    } finally {
      loading.value = false
    }
  }

  function reset() {
    results.value = null
    error.value   = ''
  }

  return { results, loading, error, analyze, reset }
}
