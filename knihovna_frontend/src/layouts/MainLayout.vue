<template>
  <q-layout view="hHh lpR fFf">
    <q-header elevated class="bg-blue-2 text-black">
      <q-toolbar>
        <q-btn
          flat
          dense
          round
          icon="menu"
          aria-label="Menu"
          @click="toggleLeftDrawer"
        />

        <q-toolbar-title>
          Knihovna
        </q-toolbar-title>

        <div>Knihovní systém</div>
      </q-toolbar>
    </q-header>

    <q-drawer
      v-model="leftDrawerOpen"
      show-if-above
      bordered
      class="bg-blue-1"
    >
      <q-list>
        <q-item-label header>
          Navigace
        </q-item-label>

        <EssentialLink
          v-for="link in essentialLinks"
          :key="link.title"
          v-bind="link"
        />
      </q-list>
    </q-drawer>

    <q-page-container>
      <router-view />
    </q-page-container>
  </q-layout>
</template>

<script>
import EssentialLink from 'components/EssentialLink.vue'

const linksList = [
  {
    title: 'Knihy',
    caption: 'Správa knih',
    icon: 'book',
    link: '/knihy'
  },
  {
    title: 'Autoři',
    caption: 'Správa autorů',
    icon: 'person',
    link: '/autori'
  },
  {
    title: 'Pobočky',
    caption: 'Správa poboček',
    icon: 'location_on',
    link: '/pobočky'
  }
]

export default {
  name: 'MainLayout',

  components: {
    EssentialLink
  },

  data() {
    return {
      leftDrawerOpen: false,
      essentialLinks: linksList
    }
  },

  methods: {
    toggleLeftDrawer() {
      this.leftDrawerOpen = !this.leftDrawerOpen
    }
  }
}
</script>
