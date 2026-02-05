import Vue from 'vue'

import Cookies from 'js-cookie'

import 'normalize.css/normalize.css' // a modern alternative to CSS resets

import Element from 'element-ui'
import './styles/element-variables.scss'
import '@/styles/index.scss' // global css

import App from './App'
import store from './store'
import router from './router'

import './icons' // icon
import './permission' // permission control
import './utils/error-log' // error log

import * as filters from './filters' // global filters

/**
 * If you don't want to use mock-server
 * you want to use MockJs for mock api
 * you can execute: mockXHR()
 *
 * Currently MockJs will be used in the production environment,
 * please remove it before going online ! ! !
 */
if (process.env.NODE_ENV === 'production') {
  const { mockXHR } = require('../mock')
  mockXHR()
}

Vue.use(Element, {
  size: Cookies.get('size') || 'medium'
})

// register global utility filters
Object.keys(filters).forEach(key => {
  Vue.filter(key, filters[key])
})

Vue.config.productionTip = false

Vue.component('YxFilter', () => import('./components/Filter'))
Vue.component('YxDataList', () => import('./components/DataList'))
Vue.component('YxEdit', () => import('./components/YX.Edit'))
Vue.component('YxModify', () => import('./components/Modify'))
Vue.component('YxField', () => import('./components/Field'))
Vue.component('YxReport', () => import('./components/report'))
Vue.component('YxEditTable', () => import('./components/EditTable'))
Vue.component('YxBasicData', () => import('./components/BasicData'))
Vue.component('YxBasicDataProperties', () => import('./components/BasicDataProperties'))

new Vue({
  el: '#app',
  router,
  store,
  render: h => h(App)
})
