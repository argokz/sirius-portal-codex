import type { ContentBlock } from '~/types'

export const usePageContent = async (slug: string) => {
  const { api } = useApi()

  const { data, refresh } = await useAsyncData<ContentBlock[]>(`page-${slug}`, () =>
    api(`/public/pages/${slug}`).catch(() => [])
  )

  return {
    blocks: data,
    refresh,
    byKey: (key: string) => data.value?.find((block) => block.key === key)
  }
}
