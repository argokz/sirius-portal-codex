export interface ContentBlock {
  id: number
  page_slug: string
  key: string
  title: string
  body: string
  cta_text?: string | null
  cta_link?: string | null
  sort_order: number
  is_active: boolean
}

export interface DemoRequestPayload {
  name: string
  company?: string
  email: string
  phone?: string
  message: string
  source?: string
}

export interface User {
  id: number
  email: string
  full_name: string
  role: string
  is_active: boolean
}
