import { createRouter, createWebHistory } from 'vue-router'
import Home from '../views/Home.vue'
import Generator from '../views/Generator.vue'
import History from '../views/History.vue'
import Settings from '../views/Settings.vue'
import Login from '../views/Login.vue'

const routes = [
  {
    path: '/login',
    name: 'Login',
    component: Login,
    meta: {
      title: '登录 - SEO内容生成器',
      requiresGuest: true
    }
  },
  {
    path: '/',
    name: 'Home',
    component: Home,
    meta: {
      title: '首页 - SEO内容生成器',
      requiresAuth: true
    }
  },
  {
    path: '/generator',
    name: 'Generator',
    component: Generator,
    meta: {
      title: '内容生成 - SEO内容生成器',
      requiresAuth: true
    }
  },
  {
    path: '/history',
    name: 'History',
    component: History,
    meta: {
      title: '历史记录 - SEO内容生成器',
      requiresAuth: true
    }
  },
  {
    path: '/settings',
    name: 'Settings',
    component: Settings,
    meta: {
      title: '设置 - SEO内容生成器',
      requiresAuth: true
    }
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// 检查用户是否已登录
function isAuthenticated() {
  const token = localStorage.getItem('access_token')
  return !!token
}

// 路由守卫
router.beforeEach((to, from, next) => {
  // 设置页面标题
  if (to.meta.title) {
    document.title = to.meta.title
  }
  
  // 检查是否需要登录
  if (to.meta.requiresAuth && !isAuthenticated()) {
    next('/login')
    return
  }
  
  // 如果已登录用户访问登录页面，重定向到首页
  if (to.meta.requiresGuest && isAuthenticated()) {
    next('/')
    return
  }
  
  next()
})

export default router