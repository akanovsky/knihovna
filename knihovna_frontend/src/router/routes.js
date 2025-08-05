const routes = [
  {
    path: '/',
    component: () => import('layouts/MainLayout.vue'),
    children: [
      { path: '', redirect: '/knihy' },
      { path: 'knihy', component: () => import('pages/KnihyPage.vue') },
      { path: 'knihy/nova', component: () => import('pages/KnihaForm.vue') },
      { path: 'knihy/:id', component: () => import('pages/KnihaDetail.vue') },
      { path: 'knihy/:id/upravit', component: () => import('pages/KnihaForm.vue') },
      { path: 'autori', component: () => import('pages/AutoriPage.vue') },
      { path: 'autori/novy', component: () => import('pages/AutorForm.vue') },
      { path: 'autori/:id', component: () => import('pages/AutorDetail.vue') },
      { path: 'autori/:id/upravit', component: () => import('pages/AutorForm.vue') },
      { path: 'pobočky', component: () => import('pages/PobockyPage.vue') },
      { path: 'pobočky/nova', component: () => import('pages/PobockaForm.vue') },
      { path: 'pobočky/:id', component: () => import('pages/PobockaDetail.vue') },
      { path: 'pobočky/:id/upravit', component: () => import('pages/PobockaForm.vue') }
    ]
  },

  // Always leave this as last one,
  // but you can also remove it
  {
    path: '/:catchAll(.*)*',
    component: () => import('pages/ErrorNotFound.vue')
  }
]

export default routes
