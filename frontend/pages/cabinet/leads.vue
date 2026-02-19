<template>
  <h1 class="text-h4 mb-4">Заявки</h1>
  <v-card rounded="xl">
    <v-card-text>
      <v-table>
        <thead>
          <tr>
            <th>ID</th>
            <th>Имя</th>
            <th>Компания</th>
            <th>E-mail</th>
            <th>Телефон</th>
            <th>Источник</th>
            <th>Статус</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="lead in leads" :key="lead.id">
            <td>{{ lead.id }}</td>
            <td>{{ lead.name }}</td>
            <td>{{ lead.company }}</td>
            <td>{{ lead.email }}</td>
            <td>{{ lead.phone }}</td>
            <td>{{ lead.source }}</td>
            <td>
              <v-select
                density="compact"
                :items="['new', 'in_progress', 'closed']"
                v-model="lead.status"
                @update:model-value="updateStatus(lead.id, lead.status)"
                hide-details
              />
            </td>
          </tr>
        </tbody>
      </v-table>
    </v-card-text>
  </v-card>
</template>

<script setup lang="ts">
definePageMeta({ middleware: 'auth', layout: 'cabinet' })
const { api } = useApi()
const leads = ref<any[]>([])

const load = async () => {
  leads.value = await api('/leads')
}

const updateStatus = async (id: number, status: string) => {
  await api(`/leads/${id}`, { method: 'PATCH', body: { status } })
}

await load()
</script>
