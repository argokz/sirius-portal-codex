<template>
  <section class="section-spacing hero-entry">
    <v-container>
      <v-row align="center">
        <v-col cols="12" md="6">
          <h1 class="text-h3 text-md-h2 font-weight-bold mb-4">{{ heroTitle }}</h1>
          <p class="text-body-1 mb-6">{{ heroBody }}</p>
          <div class="d-flex ga-3 flex-wrap">
            <v-btn color="primary" size="large" :to="heroLink">{{ heroCta }}</v-btn>
            <v-btn variant="outlined" color="secondary" size="large" to="/demo">Запросить демо</v-btn>
          </div>
        </v-col>
        <v-col cols="12" md="6">
          <v-img src="/images/main_func.png" alt="ТГИД-07" cover rounded="xl" />
        </v-col>
      </v-row>
    </v-container>
  </section>

  <section class="section-spacing">
    <v-container>
      <v-row>
        <v-col v-for="item in highlights" :key="item.title" cols="12" md="4">
          <v-card class="feature-card" rounded="xl" height="100%">
            <v-card-title>{{ item.title }}</v-card-title>
            <v-card-text>{{ item.body }}</v-card-text>
          </v-card>
        </v-col>
      </v-row>
    </v-container>
  </section>
</template>

<script setup lang="ts">
useSeo(
  'АСУП ТГИД-07 SQL для теплоснабжения',
  'АСУП ТГИД-07 — платформа для математического моделирования, паспортизации и эксплуатации тепловых сетей.',
  '/'
)

const { byKey } = await usePageContent('home')
const hero = computed(() => byKey('hero'))
const heroTitle = computed(() => hero.value?.title || 'АСУП ТГИД-07: цифровизация и эффективность систем теплоснабжения')
const heroBody = computed(() => hero.value?.body || 'Единый информационный комплекс для расчетов, паспортизации и управления эксплуатацией тепловых сетей любого масштаба.')
const heroCta = computed(() => hero.value?.cta_text || 'Узнать подробнее')
const heroLink = computed(() => hero.value?.cta_link || '/modeling')

const highlights = [
  {
    title: 'Масштабируемость',
    body: 'Работа с крупными сетями мегаполисов с разделением на магистральные и распределительные уровни.'
  },
  {
    title: 'Точность расчетов',
    body: 'Расчеты на основе реальной геодезии и физических свойств трубопроводов с учетом фактических условий.'
  },
  {
    title: 'Интеграция',
    body: 'Поддержка картографических подложек, экспорта в Excel/AutoCAD и взаимодействия с корпоративными системами.'
  }
]
</script>
