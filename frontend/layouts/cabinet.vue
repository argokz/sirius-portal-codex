<template>
  <v-app>
    <v-app-bar color="primary" density="comfortable">
      <v-toolbar-title class="text-white">CRM Сириус</v-toolbar-title>
      <v-spacer />
      <v-btn variant="text" class="text-white" to="/cabinet">Панель</v-btn>
      <v-btn variant="text" class="text-white" to="/cabinet/content">Контент</v-btn>
      <v-btn variant="text" class="text-white" to="/cabinet/media">Медиа</v-btn>
      <v-btn variant="text" class="text-white" to="/cabinet/leads">Заявки</v-btn>
      <v-btn variant="outlined" color="white" @click="onLogout">Выйти</v-btn>
    </v-app-bar>
    <v-main class="bg-grey-lighten-5">
      <v-container class="py-8 crm-shell">
        <slot />
      </v-container>
    </v-main>
  </v-app>
</template>

<script setup lang="ts">
const { logout } = useAuth()

const onLogout = () => {
  logout()
}
</script>
