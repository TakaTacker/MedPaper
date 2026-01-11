// 論文型定義
export interface Paper {
  id: string
  pubmed_id?: string
  doi?: string
  title_en: string
  title_ja?: string
  authors: string
  journal: string
  publication_date: string
  abstract_en?: string
  abstract_ja?: string
  summary_ja?: string
  keywords: string[]
  category: PaperCategory
  url?: string
  citation_count: number
  created_at: string
  updated_at: string
}

// 施術カテゴリ
export type PaperCategory =
  | 'eyelid'        // 二重・眼瞼
  | 'nose'          // 鼻
  | 'facial'        // 輪郭
  | 'injection'     // 注入治療
  | 'skin'          // 皮膚治療
  | 'liposuction'   // 脂肪吸引
  | 'breast'        // 豊胸
  | 'other'         // その他

// カテゴリラベル
export const CATEGORY_LABELS: Record<PaperCategory, string> = {
  eyelid: '二重・眼瞼',
  nose: '鼻',
  facial: '輪郭',
  injection: '注入治療',
  skin: '皮膚治療',
  liposuction: '脂肪吸引',
  breast: '豊胸',
  other: 'その他',
}

// ユーザー型定義
export interface User {
  id: string
  email: string
  name: string
  speciality?: string
  plan: UserPlan
  created_at: string
}

// ユーザープラン
export type UserPlan = 'free' | 'premium' | 'team'

// マイライブラリ
export interface UserLibrary {
  id: string
  user_id: string
  paper_id: string
  folder?: string
  tags: string[]
  memo?: string
  is_favorite: boolean
  saved_at: string
  paper?: Paper
}

// 検索フィルター
export interface SearchFilters {
  keyword?: string
  categories?: PaperCategory[]
  year_from?: number
  year_to?: number
  journals?: string[]
  sort_by?: 'date' | 'citation' | 'relevance'
}

// API レスポンス
export interface ApiResponse<T> {
  data: T
  message?: string
  error?: string
}

export interface PaginatedResponse<T> {
  data: T[]
  total: number
  page: number
  per_page: number
  total_pages: number
}

// AI要約リクエスト
export interface SummarizeRequest {
  paper_id: string
  regenerate?: boolean
}

// AI要約レスポンス
export interface SummarizeResponse {
  paper_id: string
  summary_ja: string
  generated_at: string
}
