<template>
  <div class="min-h-screen p-4 overflow-y-auto font-sans bg-slate-50 md:p-6 lg:p-8">
    <div class="max-w-[1400px] mx-auto w-full space-y-8">

      <div class="relative p-8 overflow-hidden text-white shadow-xl bg-gradient-to-br from-indigo-900 to-slate-900 rounded-3xl md:p-12 lg:p-16">
        <div class="absolute top-0 right-0 w-64 h-64 -mt-16 -mr-16 bg-white rounded-full opacity-5 blur-3xl"></div>
        <div class="absolute bottom-0 w-48 h-48 bg-indigo-500 rounded-full right-32 opacity-20 blur-3xl"></div>

        <div class="relative z-10 max-w-3xl">
          <span class="inline-block py-1.5 px-4 rounded-full bg-indigo-500/30 text-indigo-200 text-xs font-bold tracking-widest uppercase mb-6 border border-indigo-500/30">
            Platform Pemantauan Enterprise
          </span>
          <h1 class="mb-6 text-4xl font-black leading-tight md:text-5xl lg:text-6xl">
            Selamat Datang di <span class="text-transparent bg-clip-text bg-gradient-to-r from-indigo-400 to-purple-400">PIEZO PRO</span>
          </h1>
          <p class="mb-10 text-lg font-medium leading-relaxed md:text-xl text-slate-300">
            Sistem pemantauan konversi energi piezoelektrik dan deteksi anomali terintegrasi. Dirancang untuk memberikan analitik mendalam secara real-time pada infrastruktur energi cerdas.
          </p>
          <router-link to="/dashboard" class="inline-flex items-center gap-3 px-8 py-4 font-bold text-white transition-all duration-300 bg-indigo-600 shadow-lg hover:bg-indigo-500 rounded-xl shadow-indigo-600/30 hover:shadow-indigo-600/50 hover:-translate-y-1">
            Buka Dashboard
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M14 5l7 7m0 0l-7 7m7-7H3"></path></svg>
          </router-link>
        </div>
      </div>

      <div class="p-8 bg-white border shadow-sm rounded-3xl md:p-12 border-slate-200">
        <div class="max-w-4xl">
          <h2 class="mb-6 text-3xl font-extrabold text-slate-800">Apa itu Piezo Pro?</h2>
          <div class="space-y-5 text-lg leading-relaxed text-slate-600">
            <p>
              <strong>Piezo Pro</strong> adalah platform <i>Internet of Things</i> (IoT) tingkat lanjut yang dikhususkan untuk memantau kinerja sistem pemanenan energi mekanik (piezoelektrik). Sistem ini tidak hanya bertugas untuk mencatat data pergerakan, tetapi juga bertindak sebagai sistem peringatan dini yang cerdas.
            </p>
            <p>
              Dengan memanfaatkan kemampuan algoritma <strong>Machine Learning (Random Forest)</strong>, Piezo Pro secara otomatis menganalisis pola dari sensor mekanik dan kelistrikan untuk mendeteksi berbagai anomali infrastruktur—mulai dari kabel putus, korsleting arus, hingga ketidakstabilan struktur penopang—bahkan sebelum kerusakan fatal terjadi di lapangan.
            </p>
          </div>
        </div>
      </div>

      <div class="grid grid-cols-1 gap-6 md:grid-cols-3">
        <div class="p-8 transition-shadow bg-white border shadow-sm rounded-3xl border-slate-200 hover:shadow-md group">
          <div class="flex items-center justify-center mb-6 text-blue-600 transition-transform border border-blue-100 w-14 h-14 bg-blue-50 rounded-2xl group-hover:scale-110">
            <svg class="w-7 h-7" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8.111 16.404a5.5 5.5 0 017.778 0M12 20h.01m-7.08-7.071c3.904-3.905 10.236-3.905 14.141 0M1.394 9.393c5.857-5.857 15.355-5.857 21.213 0"></path></svg>
          </div>
          <h3 class="mb-3 text-xl font-bold text-slate-800">Akuisisi Data IoT</h3>
          <p class="leading-relaxed text-slate-500">
            Mengumpulkan data metrik secara langsung dari sensor kelistrikan (INA219) dan sensor kinematik (MPU6050) yang diolah melalui mikrokontroler dengan protokol komunikasi MQTT berkecepatan tinggi.
          </p>
        </div>

        <div class="p-8 transition-shadow bg-white border shadow-sm rounded-3xl border-slate-200 hover:shadow-md group">
          <div class="flex items-center justify-center mb-6 text-purple-600 transition-transform border border-purple-100 w-14 h-14 bg-purple-50 rounded-2xl group-hover:scale-110">
            <svg class="w-7 h-7" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19.428 15.428a2 2 0 00-1.022-.547l-2.387-.477a6 6 0 00-3.86.517l-.318.158a6 6 0 01-3.86.517L6.05 15.21a2 2 0 00-1.806.547M8 4h8l-1 1v5.172a2 2 0 00.586 1.414l5 5c1.26 1.26.367 3.414-1.415 3.414H4.828c-1.782 0-2.674-2.154-1.414-3.414l5-5A2 2 0 009 10.172V5L8 4z"></path></svg>
          </div>
          <h3 class="mb-3 text-xl font-bold text-slate-800">Kecerdasan Buatan</h3>
          <p class="leading-relaxed text-slate-500">
            Sistem klasifikasi multi-kelas menggunakan algoritma pemrosesan yang dilatih untuk mengenali pola getaran dan fluktuasi arus secara presisi guna menghasilkan deteksi anomali prediktif yang akurat.
          </p>
        </div>

        <div class="p-8 transition-shadow bg-white border shadow-sm rounded-3xl border-slate-200 hover:shadow-md group">
          <div class="flex items-center justify-center mb-6 transition-transform border w-14 h-14 bg-emerald-50 text-emerald-600 rounded-2xl border-emerald-100 group-hover:scale-110">
            <svg class="w-7 h-7" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 7v10c0 2.21 3.582 4 8 4s8-1.79 8-4V7M4 7c0 2.21 3.582 4 8 4s8-1.79 8-4M4 7c0-2.21 3.582-4 8-4s8 1.79 8 4m0 5c0 2.21-3.582 4-8 4s-8-1.79-8-4"></path></svg>
          </div>
          <h3 class="mb-3 text-xl font-bold text-slate-800">Analitik & Log Permanen</h3>
          <p class="leading-relaxed text-slate-500">
            Seluruh riwayat anomali dan data sensor mentah direkam dengan aman ke dalam basis data <i>backend</i> yang saling terhubung, lengkap dengan fitur ekspor instan ke format CSV untuk kebutuhan audit.
          </p>
        </div>
      </div>

    </div>
  </div>
</template>

<script>
export default {
  name: 'Welcome'
}
</script>