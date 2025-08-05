<template>
  <q-page padding>
    <div v-if="kniha" class="row">
      <div class="col-12">
        <q-card class="my-card">
          <q-card-section>
            <div class="text-h6">{{ kniha.titul }}</div>
            <div class="text-subtitle2">ISBN: {{ kniha.isbn }}</div>
          </q-card-section>

          <q-separator />

          <q-card-section>
            <div class="row q-col-gutter-md">
              <div class="col-12 col-md-6">
                <div class="text-caption text-grey">Rok vydání</div>
                <div>{{ kniha.rok_vydani }}</div>

                <div class="text-caption text-grey q-mt-md">Pobočka</div>
                <div>{{ kniha.pobocka_detail?.nazev }}</div>

                <div class="text-caption text-grey q-mt-md">Adresa pobočky</div>
                <div>{{ kniha.pobocka_detail?.adresa }}</div>
              </div>

              <div class="col-12 col-md-6">
                <div class="text-caption text-grey">Autoři</div>
                <div v-for="autor in kniha.autoři_detail" :key="autor.id">
                  {{ autor.jmeno }} {{ autor.prijmeni }}
                </div>
              </div>

              <div class="col-12 q-mt-md">
                <div class="text-caption text-grey">Popis</div>
                <div>{{ kniha.popis || 'Bez popisu' }}</div>
              </div>
            </div>
          </q-card-section>

          <q-separator />

          <q-card-actions align="right">
            <q-btn
              flat
              color="secondary"
              label="Upravit"
              :to="`/knihy/${kniha.id}/upravit`"
            />
            <q-btn
              flat
              color="negative"
              label="Smazat"
              @click="smazatKnihu"
            />
            <q-btn
              flat
              color="primary"
              label="Zpět"
              to="/knihy"
            />
          </q-card-actions>
        </q-card>
      </div>
    </div>

    <div v-else class="text-center">
      <q-spinner size="50px" color="primary" />
      <div>Načítám...</div>
    </div>
  </q-page>
</template>

<script>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useQuasar } from 'quasar'
import { api } from 'boot/axios'

export default {
  name: 'KnihaDetail',

  setup() {
    const $q = useQuasar()
    const route = useRoute()
    const router = useRouter()

    const kniha = ref(null)
    const knihaId = route.params.id

    const nacistKnihu = async () => {
      try {
        const response = await api.get(`knihy/${knihaId}/`)
        kniha.value = response.data
      } catch (error) {
        $q.notify({
          color: 'negative',
          message: 'Chyba při načítání knihy'
        })
        router.push('/knihy')
      }
    }

    const smazatKnihu = () => {
      $q.dialog({
        title: 'Potvrzení',
        message: 'Opravdu chcete smazat tuto knihu?',
        cancel: true,
        persistent: true
      }).onOk(async () => {
        try {
          await api.delete(`knihy/${knihaId}/`)
          $q.notify({
            color: 'positive',
            message: 'Kniha byla smazána'
          })
          router.push('/knihy')
        } catch (error) {
          $q.notify({
            color: 'negative',
            message: 'Chyba při mazání knihy'
          })
        }
      })
    }

    onMounted(() => {
      nacistKnihu()
    })

    return {
      kniha,
      smazatKnihu
    }
  }
}
</script>
