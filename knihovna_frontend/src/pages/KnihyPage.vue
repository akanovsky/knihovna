<template>
  <q-page padding>
    <div class="row items-center justify-between q-mb-md">
      <h1 class="text-h4">Knihy</h1>
      <q-btn
        color="primary"
        label="Přidat knihu"
        to="/knihy/nova"
        icon="add"
      />
    </div>

    <q-table
      :rows="knihy"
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
            :to="`/knihy/${props.row.id}`"
            class="q-mr-sm"
          />
          <q-btn
            size="sm"
            color="secondary"
            label="Upravit"
            :to="`/knihy/${props.row.id}/upravit`"
            class="q-mr-sm"
          />
          <q-btn
            size="sm"
            color="negative"
            label="Smazat"
            @click="smazatKnihu(props.row.id)"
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
  name: 'KnihyPage',

  setup() {
    const $q = useQuasar()
    const knihy = ref([])
    const loading = ref(false)

    const columns = [
      { name: 'id', align: 'left', label: 'ID', field: 'id', sortable: true },
      { name: 'titul', align: 'left', label: 'Titul', field: 'titul', sortable: true },
      { name: 'isbn', align: 'left', label: 'ISBN', field: 'isbn', sortable: true },
      { name: 'rok_vydani', align: 'left', label: 'Rok vydání', field: 'rok_vydani', sortable: true },
      { name: 'pobocka', align: 'left', label: 'Pobočka', field: row => row.pobocka_detail?.nazev, sortable: true },
      { name: 'akce', align: 'center', label: 'Akce', field: 'akce' }
    ]

    const initialPagination = ref({
      sortBy: 'titul',
      descending: false,
      page: 1,
      rowsPerPage: 10
    })

    const nacistKnihy = async () => {
      loading.value = true
      try {
        const response = await api.get('knihy/')
        knihy.value = response.data
      } catch (error) {
        $q.notify({
          color: 'negative',
          message: 'Chyba při načítání knih'
        })
      } finally {
        loading.value = false
      }
    }

    const smazatKnihu = (id) => {
      $q.dialog({
        title: 'Potvrzení',
        message: 'Opravdu chcete smazat tuto knihu?',
        cancel: true,
        persistent: true
      }).onOk(async () => {
        try {
          await api.delete(`knihy/${id}/`)
          $q.notify({
            color: 'positive',
            message: 'Kniha byla smazána'
          })
          await nacistKnihy()
        } catch (error) {
          $q.notify({
            color: 'negative',
            message: 'Chyba při mazání knihy'
          })
        }
      })
    }

    onMounted(() => {
      nacistKnihy()
    })

    return {
      knihy,
      columns,
      loading,
      initialPagination,
      smazatKnihu
    }
  }
}
</script>
