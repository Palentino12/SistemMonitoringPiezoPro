<template>
  <div class="flex h-screen overflow-hidden font-sans bg-slate-50">
    
    <Sidebar />
    
    <div class="flex-1 overflow-y-auto">
      
      <router-view v-slot="{ Component, route }">
        
        <keep-alive>
          <component :is="Component" v-if="route.path === '/dashboard'" :key="'dashboard'" />
        </keep-alive>
        
        <component :is="Component" v-if="route.path !== '/dashboard'" :key="route.path" />
        
      </router-view>

    </div>
    
  </div>
</template>

<script>
import Sidebar from './components/Sidebar.vue'

export default {
  components: {
    Sidebar
  }
}
</script>