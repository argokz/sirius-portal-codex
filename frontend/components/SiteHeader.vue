<template>
  <v-app-bar color="white" elevation="1" class="px-2 px-md-6">
    <NuxtLink to="/" class="d-flex align-center text-decoration-none text-black">
      <v-img src="/images/logo.png" width="44" height="44" cover class="mr-3" alt="Сириус" />
      <div>
        <div class="font-weight-bold">Сириус</div>
        <div class="text-caption">ТГИД-07</div>
      </div>
    </NuxtLink>
    <v-spacer />
    <div class="d-none d-md-flex ga-2">
      <v-btn variant="text" to="/">Главная</v-btn>
      <v-btn variant="text" to="/modeling">Моделирование</v-btn>
      <v-btn variant="text" to="/passportization">Паспортизация и ГИС</v-btn>
      <v-btn variant="text" to="/operations">Эксплуатация</v-btn>
      <v-btn variant="text" to="/web-version">Web-версия</v-btn>
      <v-btn variant="text" to="/contacts">Контакты</v-btn>
    </div>
    <v-btn color="secondary" class="ml-2" to="/demo">Демо</v-btn>
  </v-app-bar>
</template>
