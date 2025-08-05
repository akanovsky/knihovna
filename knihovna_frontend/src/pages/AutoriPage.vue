<template>
  <q-page padding>
    <div class="row items-center justify-between q-mb-md">
      <h1 class="text-h4">Autoři</h1>
      <q-btn
        color="primary"
        label="Přidat autora"
        to="/autori/novy"
        icon="add"
      />
    </div>

    <q-table
      :rows="autoři"
      :columns="columns"
      row-key="id"
      :loading="loading"
      :pagination="initialPagination"
    >
      <template v-slot:body-cell-jmeno="props">
        <q-td :props="props">
          {{ props.row.jmeno }} {{ props.row.prijmeni }}
        </q-td>
      </template>

      <template v-slot:body-cell-akce="props">
        <q-td :props="props">
          <q-btn
            size="sm"
            color="primary"
            label="Detail"
            :to="`/autori/${props.row.id}`"
            class="q-mr-sm"
          />
          <q-btn
            size="sm"
            color="secondary"
            label="Upravit"
            :to="`/autori/${props.row.id}/upravit`"
            class="q-mr-sm"
          />
          <q-btn
            size="sm"
            color="negative"
            label="Smazat"
            @click="smazatAutora(props.row.id)"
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
  name: 'AutoriPage',

  setup() {
    const $q = useQuasar()
    const autoři = ref([])
    const loading = ref(false)

    const columns = [
      { name: 'id', align: 'left', label: 'ID', field: 'id', sortable: true },
      { name: 'jmeno', align: 'left', label: 'Jméno', field: 'jmeno', sortable: true },
      { name: 'datum_narozeni', align: 'left', label: 'Datum narození', field: 'datum_narozeni', sortable: true },
      { name: 'akce', align: 'center', label: 'Akce', field: 'akce' }
    ]

    const initialPagination = ref({
      sortBy: 'prijmeni',
      descending: false,
      page: 1,
      rowsPerPage: 10
    })

    const nacistAutori = async () => {
      loading.value = true
      try {
        const response = await api.get('autori/')
        autoři.value = response.data
      } catch (error) {
        $q.notify({
          color: 'negative',
          message: 'Chyba při načítání autorů'
        })
      } finally {
        loading.value = false
      }
    }

    const smazatAutora = (id) => {
      $q.dialog({
        title: 'Potvrzení',
        message: 'Opravdu chcete smazat tohoto autora?',
        cancel: true,
        persistent: true
      }).onOk(async () => {
        try {
          await api.delete(`autori/${id}/`)
          $q.notify({
            color: 'positive',
            message: 'Autor byl smazán'
          })
          await nacistAutori()
        } catch (error) {
          $q.notify({
            color: 'negative',
            message: 'Chyba při mazání autora'
          })
        }
      })
    }

    onMounted(() => {
      nacistAutori()
    })

    return {
      autoři,
      columns,
      loading,
      initialPagination,
      smazatAutora
    }
  }
}
</script>
