export const useSeo = (title: string, description: string, path = '/', image = '/images/logo.png') => {
  const config = useRuntimeConfig()
  const canonical = `${config.public.siteUrl}${path}`

  useSeoMeta({
    title,
    description,
    ogTitle: title,
    ogDescription: description,
    ogType: 'website',
    ogUrl: canonical,
    ogImage: `${config.public.siteUrl}${image}`,
    twitterCard: 'summary_large_image',
    twitterTitle: title,
    twitterDescription: description,
    twitterImage: `${config.public.siteUrl}${image}`
  })

  useHead({
    link: [{ rel: 'canonical', href: canonical }],
    meta: [
      { name: 'robots', content: 'index, follow' },
      { property: 'og:site_name', content: 'Сириус — ТГИД-07' },
      { property: 'article:publisher', content: 'https://www.facebook.com/itwin.kz' },
      { name: 'whatsapp:title', content: title },
      { name: 'whatsapp:description', content: description }
    ]
  })
}
