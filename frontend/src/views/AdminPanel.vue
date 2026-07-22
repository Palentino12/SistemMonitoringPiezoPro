<template>
  <div class="min-h-screen p-4 overflow-y-auto font-sans bg-slate-50 md:p-6 lg:p-8">
    <div class="max-w-[1400px] mx-auto w-full">
      
      <div class="mb-8">
        <h1 class="text-3xl font-extrabold text-slate-800">Panel Kontrol Administrator</h1>
        <p class="mt-1 text-slate-500">Kelola Pengguna, Hak Akses, dan Sistem Keamanan.</p>
      </div>

      <div v-if="notification.message" :class="`mb-6 p-4 rounded-xl font-semibold text-white shadow-sm transition-all ${notification.isError ? 'bg-red-500' : 'bg-emerald-500'}`">
        {{ notification.message }}
      </div>

      <div class="overflow-hidden bg-white border shadow-sm rounded-2xl border-slate-200">
        <div class="overflow-x-auto">
          <table class="w-full text-left border-collapse">
            <thead>
              <tr class="text-sm tracking-wider uppercase border-b bg-slate-100/50 text-slate-500 border-slate-200">
                <th class="p-5 font-bold">Teknisi</th>
                <th class="p-5 font-bold">Email Utama</th>
                <th class="p-5 font-bold">Hak Akses</th>
                <th class="p-5 font-bold text-center">Tindakan</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-100">
              <tr v-for="user in users" :key="user.id" class="transition duration-150 hover:bg-slate-50/80">
                <td class="p-5">
                  <p class="text-lg font-bold text-slate-800">{{ user.username }}</p>
                  <p v-if="user.email === currentAdminEmail" class="mt-1 text-xs font-bold tracking-wider text-indigo-600 uppercase">Akun Anda</p>
                </td>
                <td class="p-5 font-medium text-slate-600">{{ user.email }}</td>
                <td class="p-5">
                  <select 
                    v-model="user.role" 
                    @change="updateRole(user.id, user.role)"
                    :disabled="user.email === currentAdminEmail"
                    class="bg-slate-50 border border-slate-300 text-slate-700 font-semibold rounded-xl px-4 py-2.5 focus:outline-none focus:ring-2 focus:ring-indigo-500 disabled:opacity-50 disabled:bg-slate-100 cursor-pointer w-48 shadow-sm">
                    <option value="admin">Admin Utama</option>
                    <option value="teknisi">Teknisi Lapangan</option>
                    <option value="visitor">Visitor Biasa</option>
                  </select>
                </td>
                <td class="p-5 text-center">
                  <button 
                    @click="deleteUser(user.id)"
                    :disabled="user.email === currentAdminEmail"
                    class="px-5 py-2.5 bg-red-50 text-red-600 font-bold rounded-xl hover:bg-red-500 hover:text-white transition-all shadow-sm disabled:opacity-30 disabled:cursor-not-allowed">
                    Hapus
                  </button>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
        
        <div v-if="isLoading" class="p-8 font-bold text-center text-indigo-500 animate-pulse">
          Memuat data dari server...
        </div>
      </div>

    </div>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  data() {
    return {
      users: [],
      isLoading: false,
      currentAdminEmail: '',
      notification: { message: '', isError: false }
    };
  },
  mounted() {
    const token = localStorage.getItem('token');
    if (token) {
      const payload = JSON.parse(atob(token.split('.')[1]));
      this.currentAdminEmail = payload.sub;
    }
    this.fetchUsers();
  },
  methods: {
    getAuthHeader() {
      return { headers: { Authorization: `Bearer ${localStorage.getItem('token')}` } };
    },
    showNotification(msg, error = false) {
      this.notification = { message: msg, isError: error };
      setTimeout(() => this.notification.message = '', 3000);
    },
    async fetchUsers() {
      this.isLoading = true;
      try {
        const response = await axios.get('http://localhost:8000/api/admin/users', this.getAuthHeader());
        this.users = response.data;
      } catch (error) {
        this.showNotification("Gagal mengambil data pengguna.", true);
      } finally {
        this.isLoading = false;
      }
    },
    async updateRole(userId, newRole) {
      try {
        await axios.put(`http://localhost:8000/api/admin/users/${userId}/role`, { role: newRole }, this.getAuthHeader());
        this.showNotification("Hak akses berhasil diperbarui!");
      } catch (error) {
        this.showNotification("Gagal mengubah hak akses.", true);
        this.fetchUsers();
      }
    },
    async deleteUser(userId) {
      if (!confirm("Hapus akun ini permanen?")) return;
      try {
        await axios.delete(`http://localhost:8000/api/admin/users/${userId}`, this.getAuthHeader());
        this.showNotification("Pengguna dihapus.");
        this.fetchUsers();
      } catch (error) {
        this.showNotification("Gagal menghapus pengguna.", true);
      }
    }
  }
}
</script>