<template>
  <q-page padding>
    <h1 class="text-h4">{{ formTitle }}</h1>

    <q-form @submit="odeslatFormular" class="q-gutter-md">
      <q-input
        filled
        v-model="form.jmeno"
        label="Jméno *"
        lazy-rules
        :rules="[val => val && val.length > 0 || 'Prosím zadejte jméno']"
      />

      <q-input
        filled
        v-model="form.prijmeni"
        label="Příjmení *"
        lazy-rules
        :rules="[val => val && val.length > 0 || 'Prosím zadejte příjmení']"
      />

      <q-input
        filled
        v-model="form.datum_narozeni"
        label="Datum narození"
        mask="####-##-##"
      >
        <template v-slot:append>
          <q-icon name="event" class="cursor-pointer">
            <q-popup-proxy cover transition-show="scale" transition-hide="scale">
              <q-date v-model="form.datum_narozeni" mask="YYYY-MM-DD">
                <div class="row items-center justify-end">
                  <q-btn v-close-popup label="Zavřít" color="primary" flat />
                </div>
              </q-date>
            </q-popup-proxy>
          </q-icon>
        </template>
      </q-input>

      <q-input
        filled
        type="textarea"
        v-model="form.biografie"
        label="Biografie"
      />

      <div>
        <q-btn label="Uložit" type="submit" color="primary" class="q-mr-sm"/>
        <q-btn label="Zrušit" type="reset" color="secondary" @click="zrusit" />
      </div>
    </q-form>
  </q-page>
</template>

<script>
import { ref, onMounted, computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useQuasar } from 'quasar'
import { api } from 'boot/axios'

export default {
  name: 'AutorForm',

  setup() {
    const $q = useQuasar()
    const route = useRoute()
    const router = useRouter()

    const form = ref({
      jmeno: '',
      prijmeni: '',
      datum_narozeni: '',
      biografie: ''
    })

    const isEdit = ref(false)
    const autorId = ref(null)

    const formTitle = computed(() => {
      return isEdit.value ? 'Úprava autora' : 'Nový autor'
    })

    const nacistData = async () => {
      if (route.params.id) {
        isEdit.value = true
        autorId.value = route.params.id

        try {
          const response = await api.get(`autori/${autorId.value}/`)
          const autor = response.data

          form.value = {
            jmeno: autor.jmeno,
            prijmeni: autor.prijmeni,
            datum_narozeni: autor.datum_narozeni || '',
            biografie: autor.biografie
          }
        } catch (error) {
          $q.notify({
            color: 'negative',
            message: 'Chyba při načítání autora'
          })
        }
      }
    }

    const odeslatFormular = async () => {
      try {
        if (isEdit.value) {
          await api.put(`autori/${autorId.value}/`, form.value)
          $q.notify({
            color: 'positive',
            message: 'Autor byl aktualizován'
          })
        } else {
          await api.post('autori/', form.value)
          $q.notify({
            color: 'positive',
            message: 'Autor byl vytvořen'
          })
        }
        router.push('/autori')
      } catch (error) {
        $q.notify({
          color: 'negative',
          message: 'Chyba při ukládání autora'
        })
      }
    }

    const zrusit = () => {
      router.push('/autori')
    }

    onMounted(() => {
      nacistData()
    })

    return {
      form,
      formTitle,
      odeslatFormular,
      zrusit
    }
  }
}
</script>
