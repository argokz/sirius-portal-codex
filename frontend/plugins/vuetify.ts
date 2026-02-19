import { createVuetify } from 'vuetify'
import {
  VApp,
  VAppBar,
  VBtn,
  VCard,
  VCardActions,
  VCardText,
  VCardTitle,
  VChip,
  VCol,
  VContainer,
  VDivider,
  VForm,
  VIcon,
  VImg,
  VList,
  VListItem,
  VListItemTitle,
  VMain,
  VNavigationDrawer,
  VRow,
  VSelect,
  VSnackbar,
  VSpacer,
  VTable,
  VTextField,
  VTextarea,
  VToolbarTitle,
  VWindow,
  VWindowItem
} from 'vuetify/components'
import { Ripple } from 'vuetify/directives'

export default defineNuxtPlugin((nuxtApp) => {
  const vuetify = createVuetify({
    ssr: true,
    components: {
      VApp,
      VAppBar,
      VBtn,
      VCard,
      VCardActions,
      VCardText,
      VCardTitle,
      VChip,
      VCol,
      VContainer,
      VDivider,
      VForm,
      VIcon,
      VImg,
      VList,
      VListItem,
      VListItemTitle,
      VMain,
      VNavigationDrawer,
      VRow,
      VSelect,
      VSnackbar,
      VSpacer,
      VTable,
      VTextField,
      VTextarea,
      VToolbarTitle,
      VWindow,
      VWindowItem
    },
    directives: { Ripple },
    theme: {
      defaultTheme: 'siriusLight',
      themes: {
        siriusLight: {
          dark: false,
          colors: {
            primary: '#1E2A78',
            secondary: '#F05A28',
            accent: '#00A6A6',
            background: '#F8FBFF'
          }
        }
      }
    }
  })

  nuxtApp.vueApp.use(vuetify)
})
