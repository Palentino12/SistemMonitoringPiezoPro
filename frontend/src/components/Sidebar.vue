<template>
  <button v-if="showSidebar" @click="isOpen = !isOpen" class="fixed z-50 p-2 text-white bg-indigo-600 shadow-lg lg:hidden top-4 left-4 rounded-xl focus:outline-none">
    <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
      <path v-if="!isOpen" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16m-7 6h7"></path>
      <path v-else stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path>
    </svg>
  </button>

  <div v-if="isOpen && showSidebar" @click="isOpen = false" class="fixed inset-0 z-40 transition-opacity bg-slate-900/80 backdrop-blur-sm lg:hidden"></div>

  <aside v-if="showSidebar" :class="[
      'fixed inset-y-0 left-0 z-40 w-80 bg-slate-900 text-slate-300 flex flex-col transition-transform duration-300 ease-in-out lg:static lg:translate-x-0 border-r border-slate-800 shadow-2xl',
      isOpen ? 'translate-x-0' : '-translate-x-full'
    ]">
    
    <div class="flex items-center justify-center h-24 border-b border-slate-800 bg-slate-900/50">
      <div class="flex items-center gap-4">
        <div class="flex items-center justify-center w-10 h-10 bg-indigo-600 shadow-lg rounded-xl shadow-indigo-600/30">
          <svg class="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z"></path></svg>
        </div>
        <h2 class="text-3xl font-black tracking-widest text-white">PIEZO<span class="text-indigo-500">PRO</span></h2>
      </div>
    </div>

    <nav class="flex-1 px-5 py-8 space-y-2 overflow-y-auto custom-scrollbar">
      
      <div class="px-4 mb-5">
        <p class="text-sm font-extrabold tracking-widest uppercase text-slate-500">Menu Utama</p>
      </div>

      <router-link to="/welcome" class="flex items-center gap-4 px-4 py-4 transition-all duration-200 rounded-xl group" :class="{'bg-indigo-600 text-white shadow-md shadow-indigo-600/20': $route.path === '/welcome', 'hover:bg-slate-800 hover:text-white text-slate-400': $route.path !== '/welcome'}">
        <svg class="w-6 h-6 transition-colors" :class="{'text-white': $route.path === '/welcome', 'text-slate-500 group-hover:text-slate-300': $route.path !== '/welcome'}" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 01-1 1h-3m-6 0a1 1 0 001-1v-4a1 1 0 011-1h2a1 1 0 011 1v4a1 1 0 001 1m-6 0h6"></path></svg>
        <span class="text-base font-bold tracking-wide">Beranda</span>
      </router-link>

      <router-link v-if="['admin', 'teknisi'].includes(userRole)" to="/dashboard" class="flex items-center gap-4 px-4 py-4 mt-2 transition-all duration-200 rounded-xl group" :class="{'bg-indigo-600 text-white shadow-md shadow-indigo-600/20': $route.path === '/dashboard', 'hover:bg-slate-800 hover:text-white text-slate-400': $route.path !== '/dashboard'}">
        <svg class="w-6 h-6 transition-colors" :class="{'text-white': $route.path === '/dashboard', 'text-slate-500 group-hover:text-slate-300': $route.path !== '/dashboard'}" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z"></path></svg>
        <span class="text-base font-bold tracking-wide">Dashboard</span>
      </router-link>

      <div v-if="userRole === 'admin'" class="px-4 mt-10 mb-3">
        <p class="text-sm font-extrabold tracking-widest uppercase text-slate-500">Administrator</p>
      </div>

      <router-link v-if="userRole === 'admin'" to="/admin" class="flex items-center gap-4 px-4 py-4 transition-all duration-200 rounded-xl group" :class="{'bg-indigo-600 text-white shadow-md shadow-indigo-600/20': $route.path === '/admin', 'hover:bg-slate-800 hover:text-white text-slate-400': $route.path !== '/admin'}">
        <svg class="w-6 h-6 transition-colors" :class="{'text-white': $route.path === '/admin', 'text-slate-500 group-hover:text-slate-300': $route.path !== '/admin'}" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10.325 4.317c.426-1.756 2.924-1.756 3.35 0a1.724 1.724 0 002.573 1.066c1.543-.94 3.31.826 2.37 2.37a1.724 1.724 0 001.065 2.572c1.756.426 1.756 2.924 0 3.35a1.724 1.724 0 00-1.066 2.573c.94 1.543-.826 3.31-2.37 2.37a1.724 1.724 0 00-2.572 1.065c-.426 1.756-2.924 1.756-3.35 0a1.724 1.724 0 00-2.573-1.066c-1.543.94-3.31-.826-2.37-2.37a1.724 1.724 0 00-1.065-2.572c-1.756-.426-1.756-2.924 0-3.35a1.724 1.724 0 001.066-2.573c-.94-1.543.826-3.31 2.37-2.37.996.608 2.296.07 2.572-1.065z"></path><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"></path></svg>
        <span class="text-base font-bold tracking-wide">Panel Admin</span>
      </router-link>
      <router-link v-if="['admin', 'teknisi'].includes(userRole)" to="/history" class="flex items-center gap-4 px-4 py-4 mt-2 transition-all duration-200 rounded-xl group" :class="{'bg-indigo-600 text-white shadow-md shadow-indigo-600/20': $route.path === '/history', 'hover:bg-slate-800 hover:text-white text-slate-400': $route.path !== '/history'}">
        <svg class="w-6 h-6 transition-colors" :class="{'text-white': $route.path === '/history', 'text-slate-500 group-hover:text-slate-300': $route.path !== '/history'}" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"></path>
        </svg>
        <span class="text-base font-bold tracking-wide">Riwayat Data</span>
      </router-link>
      
    </nav>

    <div class="p-5 border-t border-slate-800 bg-slate-900">
      <div class="flex flex-col gap-5 p-5 border bg-slate-800/50 border-slate-700/50 rounded-2xl">
        
        <div class="flex items-center gap-4">
          <div class="flex items-center justify-center w-12 h-12 text-xl font-black text-white rounded-full shadow-inner bg-gradient-to-tr from-indigo-500 to-purple-500">
            {{ username.charAt(0).toUpperCase() }}
          </div>
          <div class="flex-1 min-w-0">
            <p class="text-base font-bold text-white truncate">{{ username }}</p>
            <p class="mt-1 text-xs font-extrabold tracking-widest uppercase truncate text-slate-400" :class="userRole === 'admin' ? 'text-indigo-400' : ''">{{ userRole }}</p>
          </div>
        </div>
        
        <button @click="logout" class="flex items-center justify-center w-full gap-2 px-4 py-3 text-sm font-bold transition-all duration-300 border shadow-sm bg-slate-800 hover:bg-red-500 text-slate-300 hover:text-white rounded-xl group border-slate-700 hover:border-red-500">
          <svg class="w-5 h-5 transition-transform group-hover:-translate-x-1" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1"></path></svg>
          Keluar
        </button>

      </div>
    </div>
  </aside>
</template>

<script>
export default {
  data() {
    return {
      isOpen: false,
      userRole: '',
      username: ''
    };
  },
  computed: {
    showSidebar() {
      const hiddenRoutes = ['/login', '/register'];
      return !hiddenRoutes.includes(this.$route.path);
    }
  },
  watch: {
    $route() {
      this.userRole = localStorage.getItem('role') || 'visitor';
      this.username = localStorage.getItem('username') || 'Anonim';
      this.isOpen = false; 
    }
  },
  mounted() {
    this.userRole = localStorage.getItem('role') || 'visitor';
    this.username = localStorage.getItem('username') || 'Anonim';
  },
  methods: {
    logout() {
      localStorage.clear();
      this.isOpen = false;
      this.$router.push('/login');
    }
  }
}
</script>

<style scoped>
.custom-scrollbar::-webkit-scrollbar {
  width: 4px;
}
.custom-scrollbar::-webkit-scrollbar-track {
  background: transparent;
}
.custom-scrollbar::-webkit-scrollbar-thumb {
  background-color: #334155; 
  border-radius: 10px;
}
</style>