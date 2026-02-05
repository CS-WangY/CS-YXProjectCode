import Vue from 'vue'
import Router from 'vue-router'

Vue.use(Router)

/* Layout */
import Layout from '@/layout'

/* Router Modules */

/**
 * Note: sub-menu only appear when route children.length >= 1
 * Detail see: https://panjiachen.github.io/vue-element-admin-site/guide/essentials/router-and-nav.html
 *
 * hidden: true                   if set true, item will not show in the sidebar(default is false)
 * alwaysShow: true               if set true, will always show the root menu
 *                                if not set alwaysShow, when item has more than one children route,
 *                                it will becomes nested mode, otherwise not show the root menu
 * redirect: noRedirect           if set noRedirect will no redirect in the breadcrumb
 * name:'router-name'             the name is used by <keep-alive> (must set!!!)
 * meta : {
    roles: ['admin','editor']    control the page roles (you can set multiple roles)
    title: 'title'               the name show in sidebar and breadcrumb (recommend set)
    icon: 'svg-name'/'el-icon-x' the icon show in the sidebar
    noCache: true                if set true, the page will no be cached(default is false)
    affix: true                  if set true, the tag will affix in the tags-view
    breadcrumb: false            if set false, the item will hidden in breadcrumb(default is true)
    activeMenu: '/example/list'  if set path, the sidebar will highlight the path you set
  }
 */

/**
 * constantRoutes
 * 没有权限要求的基本页
 * 所以角色都可以访问
 */
export const constantRoutes = [{
  path: '/redirect',
  component: Layout,
  hidden: true,
  children: [{
    path: '/redirect/:path(.*)',
    component: () => import('@/views/redirect/index')
  }]
},
{
  path: '/login',
  component: () => import('@/views/login/index'),
  hidden: true
},
{
  path: '/auth-redirect',
  component: () => import('@/views/login/auth-redirect'),
  hidden: true
},
{
  path: '/404',
  component: () => import('@/views/error-page/404'),
  hidden: true
},
{
  path: '/401',
  component: () => import('@/views/error-page/401'),
  hidden: true
},
{
  path: '/',
  component: Layout,
  redirect: '/dashboard',
  children: [{
    path: 'dashboard',
    component: () => import('@/views/dashboard/index'),
    name: 'Dashboard',
    meta: {
      title: '仪表板',
      icon: 'dashboard',
      affix: true
    }
  }]
}
]

/**
 * asyncRoutes
 * 需要根据用户角色动态加载的路由
 */
export const asyncRoutes = [{
  path: '/system_manager',
  component: Layout,
  redirect: '/system_manager',
  alwaysShow: true, // will always show the root menu
  name: 'system_manager',
  meta: {
    title: '系统管理',
    icon: 'el-icon-setting',
    roles: ['admin', 'editor'] // you can set roles in root nav
  },
  children: [{
    path: 'user_management',
    component: () => import('@/views/cc_system_manager/user_management/list'),
    name: 'user_management',
    meta: {
      title: '人员管理',
      roles: ['admin'] // or you can only set roles in sub nav
    }
  },
  {
    path: 'Permission_management',
    component: () => import('@/views/cc_system_manager/Permission_management/list'),
    name: 'Permission_management',
    meta: {
      title: '权限管理',
      roles: ['admin'] // or you can only set roles in sub nav
    }
  }
  ]
},
{
  path: '/cc_archives',
  component: Layout,
  redirect: '/cc_archives',
  alwaysShow: true, // will always show the root menu
  name: 'cc_archives',
  meta: {
    title: '档案',
    icon: 'el-icon-folder-remove',
    roles: ['admin', 'editor'] // you can set roles in root nav
  },
  children: [{
    path: 'medical_institution',
    component: () => import('@/views/cc_archives/medical_institution/list'),
    name: 'medical_institution',
    meta: {
      title: '医废机构',
      roles: ['admin'] // or you can only set roles in sub nav
    }
  }, {
    path: 'Outsourcing_disposal',
    component: () => import('@/views/cc_archives/Outsourcing_disposal/list'),
    name: 'Outsourcing_disposal',
    meta: {
      title: '外委处置',
      roles: ['admin'] // or you can only set roles in sub nav
    }
  }]
}, {
  path: '/cc_sccljwz',
  component: Layout,
  redirect: '/cc_sccljwz',
  alwaysShow: true,
  name: 'cc_sccljwz',
  meta: {
    title: '生产处置及外运',
    icon: 'el-icon-setting',
    roles: ['admin', 'editor']
  },
  children: [{
    path: 'Daily_production_data',
    component: () => import('@/views/cc_sccljwz/Daily_production_data/list'),
    name: 'Daily_production_data',
    meta: {
      title: '生产日数据等级',
      roles: ['admin'] // or you can only set roles in sub nav
    }
  },
  {
    path: 'inventory',
    component: () => import('@/views/cc_sccljwz/inventory/list'),
    name: 'inventory',
    meta: {
      title: '库存管理',
      roles: ['admin'] // or you can only set roles in sub nav
    }
  },
  {
    path: 'Outward_transportation',
    component: () => import('@/views/cc_sccljwz/Outward_transportation/list'),
    name: 'Outward_transportation',
    meta: {
      title: '外运部分（出库）',
      roles: ['admin'] // or you can only set roles in sub nav
    }
  },
  {
    path: 'Warehousing_management',
    component: () => import('@/views/cc_sccljwz/Warehousing_management/list'),
    name: 'Warehousing_management',
    meta: {
      title: '入库管理',
      roles: ['admin'] // or you can only set roles in sub nav
    }
  }
  ]
}, {
  path: '/cc_physical_distribution_management',
  component: Layout,
  redirect: '/cc_physical_distribution_management',
  alwaysShow: true, // will always show the root menu
  name: 'cc_physical_distribution_management',
  meta: {
    title: '物流管理',
    icon: 'el-icon-truck',
    roles: ['admin', 'editor'] // you can set roles in root nav
  },
  children: [{
    path: 'Collection_registration',
    component: () => import('@/views/cc_physical_distribution_management/Collection_registration/list'),
    name: 'Collection_registration',
    meta: {
      title: '收集登记',
      roles: ['admin'] // or you can only set roles in sub nav
    }
  },{
    path: 'Industry',
    component: () => import('@/views/cc_physical_distribution_management/Industry/list'),
    name: 'Industry',
    meta: {
      title: '同行业处置单',
      roles: ['admin'] // or you can only set roles in sub nav
    }
  },{
    path: 'Outsourcing_disposal1',
    component: () => import('@/views/cc_physical_distribution_management/Outsourcing_disposal1/list'),
    name: 'Outsourcing_disposal1',
    meta: {
      title: '外委处置1',
      roles: ['admin'] // or you can only set roles in sub nav
    }
  },{
    path: 'Outsourcing_disposal2',
    component: () => import('@/views/cc_physical_distribution_management/Outsourcing_disposal2/list'),
    name: 'Outsourcing_disposal2',
    meta: {
      title: '外委处置2',
      roles: ['admin'] // or you can only set roles in sub nav
    }
  }]
},
{
  path: '/cc_report_form',
  component: Layout,
  redirect: '/cc_report_form',
  alwaysShow: true, // will always show the root menu
  name: 'cc_report_form',
  meta: {
    title: '报表',
    icon: 'el-icon-truck',
    roles: ['admin', 'editor'] // you can set roles in root nav
  },
  children: [{
    path: 'glbgqkrbb',
    component: () => import('@/views/cc_report_form/glbgqkrbb'),
    name: 'glbgqkrbb',
    meta: {
      title: '隔离宾馆情况日报表',
      roles: ['admin', 'editor'] // or you can only set roles in sub nav
    }
  }, {
    path: 'jgyfzyqktjb',
    component: () => import('@/views/cc_report_form/jgyfzyqktjb'),
    name: 'jgyfzyqktjb',
    meta: {
      title: '机构医废转移情况统计表',
      roles: ['admin', 'editor'] // or you can only set roles in sub nav
    }
  }, {
    path: 'ylfwqk',
    component: () => import('@/views/cc_report_form/ylfwqk'),
    name: 'ylfwqk',
    meta: {
      title: '医疗废物收集、处置、贮存情况',
      roles: ['admin', 'editor'] // or you can only set roles in sub nav
    }
  }, {
    path: 'ylfwsjcztz',
    component: () => import('@/views/cc_report_form/ylfwsjcztz'),
    name: 'ylfwsjcztz',
    meta: {
      title: '医疗废物收集处置台账',
      roles: ['admin', 'editor'] // or you can only set roles in sub nav
    }
  }, {
    path: 'ylfwyjczsyqkjlb',
    component: () => import('@/views/cc_report_form/ylfwyjczsyqkjlb'),
    name: 'ylfwyjczsyqkjlb',
    meta: {
      title: '医疗废物应急处置纸质联单使用情况记录表',
      roles: ['admin', 'editor'] // or you can only set roles in sub nav
    }
  }]
}
]

const createRouter = () => new Router({
  // mode: 'history', // require service support
  scrollBehavior: () => ({
    y: 0
  }),
  routes: constantRoutes
})

const router = createRouter()

// Detail see: https://github.com/vuejs/vue-router/issues/1234#issuecomment-357941465
export function resetRouter() {
  const newRouter = createRouter()
  router.matcher = newRouter.matcher // reset router
}

export default router
