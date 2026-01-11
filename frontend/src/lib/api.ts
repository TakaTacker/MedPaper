import axios from 'axios'
import type {
  Paper,
  PaginatedResponse,
  SearchFilters,
  UserLibrary,
  SummarizeRequest,
  SummarizeResponse
} from '@/types'

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

// リクエストインターセプター（認証トークン追加）
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

// 論文API
export const papersApi = {
  // 論文一覧取得
  list: async (params?: {
    page?: number
    per_page?: number
    category?: string
  }): Promise<PaginatedResponse<Paper>> => {
    const response = await api.get('/api/papers', { params })
    return response.data
  },

  // 論文詳細取得
  get: async (paperId: string): Promise<Paper> => {
    const response = await api.get(`/api/papers/${paperId}`)
    return response.data
  },

  // 論文検索
  search: async (filters: SearchFilters, page = 1, perPage = 20): Promise<PaginatedResponse<Paper>> => {
    const response = await api.post('/api/papers/search', {
      ...filters,
      page,
      per_page: perPage,
    })
    return response.data
  },

  // AI要約生成
  summarize: async (request: SummarizeRequest): Promise<SummarizeResponse> => {
    const response = await api.post(`/api/papers/${request.paper_id}/summarize`, request)
    return response.data
  },
}

// マイライブラリAPI
export const libraryApi = {
  // ライブラリ一覧取得
  list: async (): Promise<UserLibrary[]> => {
    const response = await api.get('/api/users/library')
    return response.data
  },

  // 論文を保存
  save: async (paperId: string, data?: {
    folder?: string
    tags?: string[]
    memo?: string
    is_favorite?: boolean
  }): Promise<UserLibrary> => {
    const response = await api.post('/api/users/library', {
      paper_id: paperId,
      ...data,
    })
    return response.data
  },

  // ライブラリ項目更新
  update: async (libraryId: string, data: Partial<UserLibrary>): Promise<UserLibrary> => {
    const response = await api.put(`/api/users/library/${libraryId}`, data)
    return response.data
  },

  // ライブラリから削除
  remove: async (libraryId: string): Promise<void> => {
    await api.delete(`/api/users/library/${libraryId}`)
  },
}

// 認証API
export const authApi = {
  // サインアップ
  signup: async (email: string, password: string, name: string) => {
    const response = await api.post('/api/auth/signup', { email, password, name })
    return response.data
  },

  // ログイン
  login: async (email: string, password: string) => {
    const response = await api.post('/api/auth/login', { email, password })
    if (response.data.access_token) {
      localStorage.setItem('access_token', response.data.access_token)
    }
    return response.data
  },

  // ログアウト
  logout: () => {
    localStorage.removeItem('access_token')
  },

  // 現在のユーザー取得
  me: async () => {
    const response = await api.get('/api/auth/me')
    return response.data
  },
}

export default api
