<template>
  <q-page padding>
    <h1 class="text-h4">{{ formTitle }}</h1>

    <q-form @submit="odeslatFormular" class="q-gutter-md">
      <q-input
        filled
        v-model="form.nazev"
        label="Název *"
        lazy-rules
        :rules="[val => val && val.length > 0 || 'Prosím zadejte název']"
      />

      <q-input
        filled
        type="textarea"
        v-model="form.adresa"
        label="Adresa *"
        lazy-rules
        :rules="[val => val && val.length > 0 || 'Prosím zadejte adresu']"
      />

      <q-input
        filled
        v-model="form.telefon"
        label="Telefon"
      />

      <q-input
        filled
        type="email"
        v-model="form.email"
        label="Email"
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
  name: 'PobockaForm',

  setup() {
    const $q = useQuasar()
    const route = useRoute()
    const router = useRouter()

    const form = ref({
      nazev: '',
      adresa: '',
      telefon: '',
      email: ''
    })

    const isEdit = ref(false)
    const pobockaId = ref(null)

    const formTitle = computed(() => {
      return isEdit.value ? 'Úprava pobočky' : 'Nová pobočka'
    })

    const nacistData = async () => {
      if (route.params.id) {
        isEdit.value = true
        pobockaId.value = route.params.id

        try {
          const response = await api.get(`pobočky/${pobockaId.value}/`)
          const pobocka = response.data

          form.value = {
            nazev: pobocka.nazev,
            adresa: pobocka.adresa,
            telefon: pobocka.telefon,
            email: pobocka.email
          }
        } catch (error) {
          $q.notify({
            color: 'negative',
            message: 'Chyba při načítání pobočky'
          })
        }
      }
    }

    const odeslatFormular = async () => {
      try {
        if (isEdit.value) {
          await api.put(`pobočky/${pobockaId.value}/`, form.value)
          $q.notify({
            color: 'positive',
            message: 'Pobočka byla aktualizována'
          })
        } else {
          await api.post('pobočky/', form.value)
          $q.notify({
            color: 'positive',
            message: 'Pobočka byla vytvořena'
          })
        }
        router.push('/pobočky')
      } catch (error) {
        $q.notify({
          color: 'negative',
          message: 'Chyba při ukládání pobočky'
        })
      }
    }

    const zrusit = () => {
      router.push('/pobočky')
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
