<template>
  <q-page padding>
    <div v-if="loading" class="text-center">
      <q-spinner size="50px" color="primary" />
      <div>Načítám data...</div>
    </div>

    <div v-else>
      <h1 class="text-h4">{{ formTitle }}</h1>

      <q-form @submit="odeslatFormular" class="q-gutter-md">
        <q-input
          filled
          v-model="form.titul"
          label="Titul *"
          lazy-rules
          :rules="[val => val && val.length > 0 || 'Prosím zadejte titul']"
        />

        <q-input
          filled
          v-model="form.isbn"
          label="ISBN *"
          lazy-rules
          :rules="[val => val && val.length > 0 || 'Prosím zadejte ISBN']"
        />

        <q-input
          filled
          type="number"
          v-model.number="form.rok_vydani"
          label="Rok vydání *"
          lazy-rules
          :rules="[val => val && val > 0 || 'Prosím zadejte rok vydání']"
        />

        <q-select
          filled
          v-model="form.pobocka"
          :options="pobočkyFormatted"
          option-value="value"
          option-label="label"
          label="Pobočka *"
          emit-value
          map-options
          lazy-rules
          :rules="[val => val !== null && val !== '' || 'Prosím vyberte pobočku']"
        />

        <q-select
          filled
          v-model="form.autoři"
          :options="autořiFormatted"
          option-value="value"
          option-label="label"
          label="Autoři"
          multiple
          emit-value
          map-options
          use-chips
        />

        <q-input
          filled
          type="textarea"
          v-model="form.popis"
          label="Popis"
        />

        <div>
          <q-btn label="Uložit" type="submit" color="primary" class="q-mr-sm"/>
          <q-btn label="Zrušit" type="reset" color="secondary" @click="zrusit" />
        </div>
      </q-form>
    </div>
  </q-page>
</template>

<script>
import { ref, onMounted, computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useQuasar } from 'quasar'
import { api } from 'boot/axios'

export default {
  name: 'KnihaForm',

  setup() {
    const $q = useQuasar()
    const route = useRoute()
    const router = useRouter()

    const form = ref({
      titul: '',
      isbn: '',
      rok_vydani: null,
      popis: '',
      pobocka: null,
      autoři: []
    })

    const autoři = ref([])
    const pobočky = ref([])
    const isEdit = ref(false)
    const knihaId = ref(null)
    const loading = ref(false)

    // Formátovaná data pro selecty
    const autořiFormatted = computed(() => {
      return autoři.value.map(autor => ({
        value: autor.id,
        label: `${autor.jmeno} ${autor.prijmeni}`
      }))
    })

    const pobočkyFormatted = computed(() => {
      return pobočky.value.map(pobocka => ({
        value: pobocka.id,
        label: pobocka.nazev
      }))
    })

    const formTitle = computed(() => {
      return isEdit.value ? 'Úprava knihy' : 'Nová kniha'
    })

    const nacistMasterData = async () => {
      try {
        // Načíst autory
        const autoriResponse = await api.get('autori/')
        autoři.value = autoriResponse.data

        // Načíst pobočky
        const pobockyResponse = await api.get('pobočky/')
        pobočky.value = pobockyResponse.data
      } catch (error) {
        console.error('Chyba při načítání master dat:', error)
        $q.notify({
          color: 'negative',
          message: 'Chyba při načítání základních dat'
        })
        throw error
      }
    }

    const nacistKnihuData = async (id) => {
      try {
        const knihaResponse = await api.get(`knihy/${id}/`)
        const kniha = knihaResponse.data

        form.value = {
          titul: kniha.titul || '',
          isbn: kniha.isbn || '',
          rok_vydani: kniha.rok_vydani || null,
          popis: kniha.popis || '',
          pobocka: kniha.pobocka || null,
          autoři: Array.isArray(kniha.autoři) ? kniha.autoři.map(a => a.id) : []
        }
      } catch (error) {
        console.error('Chyba při načítání knihy:', error)
        $q.notify({
          color: 'negative',
          message: 'Chyba při načítání knihy'
        })
        throw error
      }
    }

    const nacistData = async () => {
      loading.value = true
      try {
        // Vždy načti základní data (autoři, pobočky)
        await nacistMasterData()

        // Pokud je úprava, načti data konkrétní knihy
        if (route.params.id) {
          isEdit.value = true
          knihaId.value = route.params.id
          await nacistKnihuData(knihaId.value)
        }
      } catch (error) {
        console.error('Celková chyba při načítání dat:', error)
        $q.notify({
          color: 'negative',
          message: 'Chyba při načítání dat'
        })
      } finally {
        loading.value = false
      }
    }

    const odeslatFormular = async () => {
      try {
        const formData = {
          titul: form.value.titul,
          isbn: form.value.isbn,
          rok_vydani: form.value.rok_vydani,
          popis: form.value.popis,
          pobocka: form.value.pobocka,
          autoři: form.value.autoři || []
        }

        if (isEdit.value && knihaId.value) {
          await api.put(`knihy/${knihaId.value}/`, formData)
          $q.notify({
            color: 'positive',
            message: 'Kniha byla aktualizována'
          })
        } else {
          await api.post('knihy/', formData)
          $q.notify({
            color: 'positive',
            message: 'Kniha byla vytvořena'
          })
        }
        router.push('/knihy')
      } catch (error) {
        console.error('Chyba při ukládání:', error)
        const errorMessage = error.response?.data
          ? typeof error.response.data === 'object'
            ? JSON.stringify(error.response.data)
            : error.response.data
          : 'Neznámá chyba'
        $q.notify({
          color: 'negative',
          message: 'Chyba při ukládání knihy: ' + errorMessage
        })
      }
    }

    const zrusit = () => {
      router.push('/knihy')
    }

    onMounted(() => {
      nacistData()
    })

    return {
      form,
      autoři,
      pobočky,
      autořiFormatted,
      pobočkyFormatted,
      formTitle,
      loading,
      odeslatFormular,
      zrusit
    }
  }
}
</script>
