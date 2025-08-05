<template>
  <q-page padding>
    <div v-if="autor" class="row">
      <div class="col-12">
        <q-card class="my-card">
          <q-card-section>
            <div class="text-h6">{{ autor.jmeno }} {{ autor.prijmeni }}</div>
            <div v-if="autor.datum_narozeni" class="text-subtitle2">
              Datum narození: {{ autor.datum_narozeni }}
            </div>
          </q-card-section>

          <q-separator />

          <q-card-section>
            <div class="text-caption text-grey">Biografie</div>
            <div>{{ autor.biografie || 'Bez biografie' }}</div>

            <div v-if="knihy && knihy.length > 0" class="q-mt-md">
              <div class="text-caption text-grey">Knihy autora</div>
              <q-list bordered separator>
                <q-item
                  v-for="kniha in knihy"
                  :key="kniha.id"
                  clickable
                  :to="`/knihy/${kniha.id}`"
                >
                  <q-item-section>
                    <q-item-label>{{ kniha.titul }}</q-item-label>
                    <q-item-label caption>Pobočka: {{ kniha.pobocka_detail?.nazev }}</q-item-label>
                  </q-item-section>
                </q-item>
              </q-list>
            </div>
          </q-card-section>

          <q-separator />

          <q-card-actions align="right">
            <q-btn
              flat
              color="secondary"
              label="Upravit"
              :to="`/autori/${autor.id}/upravit`"
            />
            <q-btn
              flat
              color="negative"
              label="Smazat"
              @click="smazatAutora"
            />
            <q-btn
              flat
              color="primary"
              label="Zpět"
              to="/autori"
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
  name: 'AutorDetail',

  setup() {
    const $q = useQuasar()
    const route = useRoute()
    const router = useRouter()

    const autor = ref(null)
    const knihy = ref([])
    const autorId = route.params.id

    const nacistAutora = async () => {
      try {
        const response = await api.get(`autori/${autorId}/`)
        autor.value = response.data

        // Načíst knihy autora
        const knihyResponse = await api.get('knihy/')
        knihy.value = knihyResponse.data.filter(k =>
          k.autoři.some(a => a.id === parseInt(autorId))
        )
      } catch (error) {
        $q.notify({
          color: 'negative',
          message: 'Chyba při načítání autora'
        })
        router.push('/autori')
      }
    }

    const smazatAutora = () => {
      $q.dialog({
        title: 'Potvrzení',
        message: 'Opravdu chcete smazat tohoto autora? Tato akce smaže i všechny vazby na knihy.',
        cancel: true,
        persistent: true
      }).onOk(async () => {
        try {
          await api.delete(`autori/${autorId}/`)
          $q.notify({
            color: 'positive',
            message: 'Autor byl smazán'
          })
          router.push('/autori')
        } catch (error) {
          $q.notify({
            color: 'negative',
            message: 'Chyba při mazání autora'
          })
        }
      })
    }

    onMounted(() => {
      nacistAutora()
    })

    return {
      autor,
      knihy,
      smazatAutora
    }
  }
}
</script>
