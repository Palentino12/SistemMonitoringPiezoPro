<template>
  <div class="min-h-screen p-4 font-sans bg-slate-100 text-slate-800 md:p-6 lg:p-8">
    <div class="max-w-[1400px] mx-auto w-full">
      <div class="flex flex-col justify-between gap-4 mb-6 md:flex-row md:items-center">
        <div>
          <h1 class="text-3xl font-extrabold text-slate-900">Riwayat Pendeteksian</h1>
          <p class="mt-1 text-sm text-slate-500">Arsip keseluruhan data sistem konversi energi piezoelektrik</p>
        </div>
        <button @click="downloadCSV" class="flex items-center gap-2 px-5 py-2.5 bg-indigo-600 text-white font-bold rounded-xl hover:bg-indigo-700 transition shadow-md">
          <span>⬇️</span> Ekspor Laporan (CSV)
        </button>
      </div>

      <div class="flex flex-wrap items-end gap-4 p-6 mb-6 bg-white border shadow-sm rounded-2xl border-slate-200">
        <div>
          <label class="block mb-1 text-xs font-bold text-slate-500">Mulai Tanggal</label>
          <input type="date" v-model="filters.start" class="px-3 py-2 text-sm border rounded-lg outline-none border-slate-300 focus:ring focus:ring-indigo-200">
        </div>
        <div>
          <label class="block mb-1 text-xs font-bold text-slate-500">Sampai Tanggal</label>
          <input type="date" v-model="filters.end" class="px-3 py-2 text-sm border rounded-lg outline-none border-slate-300 focus:ring focus:ring-indigo-200">
        </div>
        <div>
          <label class="block mb-1 text-xs font-bold text-slate-500">Status Mesin</label>
          <select v-model="filters.status" class="px-3 py-2 text-sm border rounded-lg outline-none border-slate-300 focus:ring focus:ring-indigo-200">
            <option value="Semua">Semua Kategori</option>
            <option value="Normal">Normal</option>
            <option value="Anomali">Anomali</option>
          </select>
        </div>
        <div class="flex gap-2">
          <button @click="fetchHistory(1)" class="p-2.5 bg-slate-800 text-white rounded-lg hover:bg-slate-900 transition shadow-sm" title="Terapkan Filter">
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 4a1 1 0 011-1h16a1 1 0 011 1v2.586a1 1 0 01-.293.707l-6.414 6.414a1 1 0 00-.293.707V17l-4 4v-6.586a1 1 0 00-.293-.707L3.293 7.293A1 1 0 013 6.586V4z"></path>
            </svg>
          </button>
          
          <button @click="resetFilter" class="p-2.5 bg-white text-slate-500 border border-slate-300 rounded-lg hover:bg-slate-100 transition shadow-sm" title="Reset Pencarian">
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15"></path>
            </svg>
          </button>
        </div>
      </div>

      <div class="overflow-hidden bg-white border shadow-sm rounded-2xl border-slate-200">
        <div class="overflow-x-auto">
          <table class="w-full text-left border-collapse">
            <thead>
              <tr class="border-b bg-slate-50 border-slate-200">
                <th class="p-4 text-sm font-bold text-slate-600">Waktu & Tanggal</th>
                <th class="p-4 text-sm font-bold text-slate-600">Volt (V)</th>
                <th class="p-4 text-sm font-bold text-slate-600">Arus (mA)</th>
                <th class="p-4 text-sm font-bold text-slate-600">Daya (mW)</th>
                <th class="p-4 text-sm font-bold text-slate-600">Acc X</th>
                <th class="p-4 text-sm font-bold text-slate-600">Acc Y</th>
                <th class="p-4 text-sm font-bold text-slate-600">Acc Z</th>
                <th class="p-4 text-sm font-bold text-slate-600">Status</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="item in historyData" :key="item.id" class="border-b border-slate-100 hover:bg-slate-50">
                <td class="p-4 text-sm font-medium text-slate-700">{{ formatWaktu(item.waktu) }}</td>
                <td class="p-4 text-sm text-slate-700">{{ item.tegangan }}</td>
                <td class="p-4 text-sm text-slate-700">{{ item.arus }}</td>
                <td class="p-4 text-sm font-bold text-slate-700">{{ item.daya }}</td>
                <td class="p-4 text-sm text-slate-700">{{ item.acc_x }}</td>
                <td class="p-4 text-sm text-slate-700">{{ item.acc_y }}</td>
                <td class="p-4 text-sm text-slate-700">{{ item.acc_z }}</td>
                <td class="p-4">
                  <span :class="['px-2 py-1 rounded-md text-[10px] font-extrabold shadow-sm', (item.status_mesin || '').includes('Anomali') ? 'bg-red-100 text-red-600 border border-red-200' : 'bg-emerald-100 text-emerald-600 border border-emerald-200']">
                    {{ item.status_mesin || 'Normal' }}
                  </span>
                </td>
              </tr>
              <tr v-if="historyData.length === 0">
                <td colspan="8" class="p-6 font-medium text-center text-slate-500">Data tidak ditemukan pada rentang waktu ini.</td>
              </tr>
            </tbody>
          </table>
        </div>

        <div class="flex flex-wrap items-center justify-between gap-4 p-4 border-t bg-slate-50 border-slate-200">
          <p class="text-sm font-medium text-slate-500">Total: {{ totalData }} rekaman</p>
          <div class="flex items-center gap-3">
            <button @click="changePage(currentPage - 1)" :disabled="currentPage === 1" class="px-4 py-2 text-sm font-bold transition bg-white border rounded-lg border-slate-300 text-slate-700 hover:bg-slate-100 disabled:opacity-50 disabled:cursor-not-allowed">Sebelumnya</button>
            <span class="text-sm font-bold text-slate-700">Halaman {{ currentPage }} dari {{ totalPages || 1 }}</span>
            <button @click="changePage(currentPage + 1)" :disabled="currentPage === totalPages || totalPages === 0" class="px-4 py-2 text-sm font-bold transition bg-white border rounded-lg border-slate-300 text-slate-700 hover:bg-slate-100 disabled:opacity-50 disabled:cursor-not-allowed">Selanjutnya</button>
          </div>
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
      historyData: [],
      totalData: 0,
      currentPage: 1,
      limit: 50, 
      filters: {
        start: '',
        end: '',
        status: 'Semua'
      }
    }
  },
  mounted() {
    this.fetchHistory();
  },
  computed: {
    totalPages() {
      return Math.ceil(this.totalData / this.limit);
    }
  },
  methods: {
    formatWaktu(waktuStr) {
      if (!waktuStr) return "-";
      const dt = new Date(waktuStr);
      return dt.toLocaleString('id-ID', { year: 'numeric', month: 'short', day: 'numeric', hour: '2-digit', minute: '2-digit', second: '2-digit' });
    },
    async fetchHistory(page = this.currentPage) {
      try {
        const token = localStorage.getItem('token');
        const params = {
          page: page,
          limit: this.limit,
          status: this.filters.status,
        };
        
        if (this.filters.start && this.filters.end) {
          params.start = this.filters.start;
          params.end = this.filters.end;
        }

        const response = await axios.get('http://localhost:8000/api/sensor/history', {
          headers: { Authorization: `Bearer ${token}` },
          params: params
        });

        this.historyData = response.data.data;
        this.totalData = response.data.total;
        this.currentPage = response.data.page;
      } catch (error) {
        console.error("Gagal memuat riwayat:", error);
      }
    },
    changePage(newPage) {
      if (newPage > 0 && newPage <= this.totalPages) {
        this.fetchHistory(newPage);
      }
    },
    resetFilter() {
      this.filters = { start: '', end: '', status: 'Semua' };
      this.fetchHistory(1);
    },
    async downloadCSV() {
      try {
        const token = localStorage.getItem('token');
        const response = await axios.get('http://localhost:8000/api/sensor/export', {
          headers: { Authorization: `Bearer ${token}` },
          responseType: 'blob',
          params: {
            start: this.filters.start,
            end: this.filters.end,
            status: this.filters.status !== 'Semua' ? this.filters.status : null
          }
        });
        const url = window.URL.createObjectURL(new Blob([response.data]));
        const link = document.createElement('a');
        link.href = url;
        link.setAttribute('download', `Riwayat_Piezo_${new Date().toISOString().slice(0,10)}.csv`);
        document.body.appendChild(link);
        link.click();
      } catch (error) {
        console.error("Error CSV Download:", error);
        alert("Gagal mengekspor Laporan CSV. Periksa terminal backend Anda.");
      }
    }
  }
}
</script>