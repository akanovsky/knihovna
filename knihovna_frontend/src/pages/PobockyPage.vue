<template>
  <q-page padding>
    <div class="row items-center justify-between q-mb-md">
      <h1 class="text-h4">Pobočky</h1>
      <q-btn
        color="primary"
        label="Přidat pobočku"
        to="/pobočky/nova"
        icon="add"
      />
    </div>

    <q-table
      :rows="pobočky"
      :columns="columns"
      row-key="id"
      :loading="loading"
      :pagination="initialPagination"
    >
      <template v-slot:body-cell-akce="props">
        <q-td :props="props">
          <q-btn
            size="sm"
            color="primary"
            label="Detail"
            :to="`/pobočky/${props.row.id}`"
            class="q-mr-sm"
          />
          <q-btn
            size="sm"
            color="secondary"
            label="Upravit"
            :to="`/pobočky/${props.row.id}/upravit`"
            class="q-mr-sm"
          />
          <q-btn
            size="sm"
            color="negative"
            label="Smazat"
            @click="smazatPobocku(props.row.id)"
          />
        </q-td>
      </template>
    </q-table>
  </q-page>
</template>

<script>
import { ref, onMounted } from 'vue'
import { useQuasar } from 'quasar'
import { api } from 'boot/axios'

export default {
  name: 'PobockyPage',

  setup() {
    const $q = useQuasar()
    const pobočky = ref([])
    const loading = ref(false)

    const columns = [
      { name: 'id', align: 'left', label: 'ID', field: 'id', sortable: true },
      { name: 'nazev', align: 'left', label: 'Název', field: 'nazev', sortable: true },
      { name: 'adresa', align: 'left', label: 'Adresa', field: 'adresa', sortable: true },
      { name: 'telefon', align: 'left', label: 'Telefon', field: 'telefon', sortable: true },
      { name: 'email', align: 'left', label: 'Email', field: 'email', sortable: true },
      { name: 'akce', align: 'center', label: 'Akce', field: 'akce' }
    ]

    const initialPagination = ref({
      sortBy: 'nazev',
      descending: false,
      page: 1,
      rowsPerPage: 10
    })

    const nacistPobocky = async () => {
      loading.value = true
      try {
        const response = await api.get('pobočky/')
        pobočky.value = response.data
      } catch (error) {
        $q.notify({
          color: 'negative',
          message: 'Chyba při načítání poboček'
        })
      } finally {
        loading.value = false
      }
    }

    const smazatPobocku = (id) => {
      $q.dialog({
        title: 'Potvrzení',
        message: 'Opravdu chcete smazat tuto pobočku?',
        cancel: true,
        persistent: true
      }).onOk(async () => {
        try {
          await api.delete(`pobočky/${id}/`)
          $q.notify({
            color: 'positive',
            message: 'Pobočka byla smazána'
          })
          await nacistPobocky()
        } catch (error) {
          $q.notify({
            color: 'negative',
            message: 'Chyba při mazání pobočky'
          })
        }
      })
    }

    onMounted(() => {
      nacistPobocky()
    })

    return {
      pobočky,
      columns,
      loading,
      initialPagination,
      smazatPobocku
    }
  }
}
</script>
