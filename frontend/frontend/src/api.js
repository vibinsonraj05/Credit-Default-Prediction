import axios from 'axios'

const configuredUrl = import.meta.env.VITE_API_URL?.trim().replace(/\/$/, '')
const API_URL = configuredUrl || (import.meta.env.DEV ? 'http://127.0.0.1:5000' : '')

const api = axios.create({ baseURL: API_URL, timeout: 20000 })

function ensureApiUrl() {
  if (!API_URL) {
    const error = new Error('The API URL is not configured. Set VITE_API_URL in the Vercel project settings and redeploy.')
    error.code = 'API_URL_MISSING'
    throw error
  }
}

export async function loginCustomer(credentials) {
  ensureApiUrl()
  return api.post('/login', credentials)
}

export async function predictCustomer(features) {
  ensureApiUrl()
  return api.post('/predict', features)
}

export function getApiErrorMessage(error) {
  if (error?.code === 'API_URL_MISSING') return error.message
  if (error?.response?.data?.error) return error.response.data.error
  if (error?.code === 'ECONNABORTED') return 'The API request timed out. Please try again.'
  if (error?.message === 'Network Error') {
    return 'Could not reach the Flask API. Check its deployment, URL, and allowed frontend origin.'
  }
  return 'The request could not be completed. Please try again.'
}

export default api
