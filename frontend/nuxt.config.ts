import vuetify from 'vite-plugin-vuetify'

export default defineNuxtConfig({
  compatibilityDate: '2025-01-20',
  devtools: { enabled: true },
  css: [
    '@mdi/font/css/materialdesignicons.css',
    'vuetify/styles',
    '~/assets/css/main.css'
  ],
  build: {
    transpile: ['vuetify']
  },
  runtimeConfig: {
    apiSecret: '',
    public: {
      apiBase: process.env.NUXT_PUBLIC_API_BASE || 'http://localhost:8000/api/v1',
      siteUrl: 'https://itwin.kz'
    }
  },
  vite: {
    ssr: {
      noExternal: ['vuetify']
    }
  },
  hooks: {
    'vite:extendConfig': (config) => {
      config.plugins = config.plugins || []
      config.plugins.push(vuetify({ autoImport: false }))
    }
  },
  app: {
    head: {
      titleTemplate: '%s | Сириус - ТГИД-07',
      meta: [
        { name: 'viewport', content: 'width=device-width, initial-scale=1' },
        { charset: 'utf-8' },
        { name: 'theme-color', content: '#1E2A78' },
        { name: 'facebook-domain-verification', content: 'itwin-kz' }
      ],
      link: [
        { rel: 'icon', type: 'image/png', href: '/favicon.png' },
        { rel: 'apple-touch-icon', href: '/apple-touch-icon.png' }
      ]
    }
  }
})
