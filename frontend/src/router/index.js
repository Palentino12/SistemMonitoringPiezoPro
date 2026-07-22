import { createRouter, createWebHistory } from 'vue-router'
import Login from '../views/Login.vue'
import Register from '../views/Register.vue'
import Dashboard from '../views/Dashboard.vue'
import Welcome from '../views/Welcome.vue'
import AdminPanel from '../views/AdminPanel.vue'
import History from '../views/History.vue'

const routes = [
  { path: '/', redirect: '/login' },
  { path: '/login', component: Login },
  { path: '/register', component: Register },
  { 
    path: '/welcome', 
    component: Welcome, 
    meta: { requiresAuth: true } 
  },
  { 
    path: '/dashboard', 
    component: Dashboard, 
    meta: { requiresAuth: true, allowedRoles: ['admin', 'teknisi'] } 
  },
  { 
    path: '/admin', 
    component: AdminPanel, 
    meta: { requiresAuth: true, allowedRoles: ['admin'] } 
  },
  { 
    path: '/history', 
    component: History, 
    meta: { requiresAuth: true, allowedRoles: ['admin', 'teknisi'] } 
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// Satpam Rute (Route Guard)
router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('token');
  const userRole = localStorage.getItem('role');

  if (to.meta.requiresAuth && !token) {
    // Jika belum login, lempar ke halaman login
    next('/login');
  } else if (to.meta.allowedRoles && !to.meta.allowedRoles.includes(userRole)) {
    // Jika role tidak sesuai, tolak akses dan lempar ke welcome
    alert("Akses Ditolak: Anda tidak memiliki izin untuk halaman ini.");
    next('/welcome');
  } else {
    // Jika aman, persilakan masuk
    next();
  }
})

export default router