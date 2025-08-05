<template>
  <q-page padding>
    <div v-if="pobocka" class="row">
      <div class="col-12">
        <q-card class="my-card">
          <q-card-section>
            <div class="text-h6">{{ pobocka.nazev }}</div>
          </q-card-section>

          <q-separator />

          <q-card-section>
            <div class="row q-col-gutter-md">
              <div class="col-12 col-md-6">
                <div class="text-caption text-grey">Adresa</div>
                <div>{{ pobocka.adresa }}</div>

                <div class="text-caption text-grey q-mt-md">Telefon</div>
                <div>{{ pobocka.telefon || 'Neuvedeno' }}</div>
              </div>

              <div class="col-12 col-md-6">
                <div class="text-caption text-grey">Email</div>
                <div>{{ pobocka.email || 'Neuvedeno' }}</div>

                <div v-if="knihy && knihy.length > 0" class="q-mt-md">
                  <div class="text-caption text-grey">Počet knih: {{ knihy.length }}</div>
                </div>
              </div>

              <div class="col-12 q-mt-md" v-if="knihy && knihy.length > 0">
                <div class="text-caption text-grey">Knihy v této pobočce</div>
                <q-list bordered separator>
                  <q-item
                    v-for="kniha in knihy"
                    :key="kniha.id"
                    clickable
                    :to="`/knihy/${kniha.id}`"
                  >
                    <q-item-section>
                      <q-item-label>{{ kniha.titul }}</q-item-label>
                      <q-item-label caption>
                        Autoři: {{ kniha.autoři_detail.map(a => `${a.jmeno} ${a.prijmeni}`).join(', ') }}
                      </q-item-label>
                    </q-item-section>
                  </q-item>
                </q-list>
              </div>
            </div>
          </q-card-section>

          <q-separator />

          <q-card-actions align="right">
            <q-btn
              flat
              color="secondary"
              label="Upravit"
              :to="`/pobočky/${pobocka.id}/upravit`"
            />
            <q-btn
              flat
              color="negative"
              label="Smazat"
              @click="smazatPobocku"
            />
            <q-btn
              flat
              color="primary"
              label="Zpět"
              to="/pobočky"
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
  name: 'PobockaDetail',

  setup() {
    const $q = useQuasar()
    const route = useRoute()
    const router = useRouter()

    const pobocka = ref(null)
    const knihy = ref([])
    const pobockaId = route.params.id

    const nacistPobocku = async () => {
      try {
        const response = await api.get(`pobočky/${pobockaId}/`)
        pobocka.value = response.data

        // Načíst knihy v pobočce
        const knihyResponse = await api.get('knihy/')
        knihy.value = knihyResponse.data.filter(k =>
          k.pobocka === parseInt(pobockaId)
        )
      } catch (error) {
        $q.notify({
          color: 'negative',
          message: 'Chyba při načítání pobočky'
        })
        router.push('/pobočky')
      }
    }

    const smazatPobocku = () => {
      $q.dialog({
        title: 'Potvrzení',
        message: 'Opravdu chcete smazat tuto pobočku?',
        cancel: true,
        persistent: true
      }).onOk(async () => {
        try {
          await api.delete(`pobočky/${pobockaId}/`)
          $q.notify({
            color: 'positive',
            message: 'Pobočka byla smazána'
          })
          router.push('/pobočky')
        } catch (error) {
          $q.notify({
            color: 'negative',
            message: 'Chyba při mazání pobočky'
          })
        }
      })
    }

    onMounted(() => {
      nacistPobocku()
    })

    return {
      pobocka,
      knihy,
      smazatPobocku
    }
  }
}
</script>
