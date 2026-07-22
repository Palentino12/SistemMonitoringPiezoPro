<template>
  <div class="min-h-screen p-4 font-sans bg-slate-100 text-slate-800 md:p-6 lg:p-8">
    <div class="max-w-[1400px] mx-auto w-full">
      
      <div class="flex flex-col justify-between gap-4 mb-6 xl:flex-row xl:items-center">
        <div>
          <h1 class="text-3xl font-extrabold text-slate-900">Dashboard IoT</h1>
          <p class="mt-1 text-sm text-slate-500">Pemantauan Piezoelektrik Real-Time</p>
        </div>
        
        <div class="flex flex-wrap items-center gap-3">
          <div :class="['px-4 py-2.5 rounded-xl flex items-center gap-3 font-bold shadow-sm border transition-colors text-sm', 
              deviceStatus === 'ONLINE' ? 'bg-emerald-50 border-emerald-200 text-emerald-700' : 'bg-red-50 border-red-200 text-red-700']">
            <span :class="['w-3 h-3 rounded-full', deviceStatus === 'ONLINE' ? 'bg-emerald-500 animate-pulse' : 'bg-red-500']"></span>
            ESP-01: {{ deviceStatus }}
          </div>

          <div class="px-4 py-2.5 rounded-xl flex items-center gap-2 font-bold shadow-sm border bg-white text-sm">
            <span v-if="bateraiLevel === -1" class="text-slate-400">🔋 Baterai: Tidak Dipasang</span>
            <span v-else-if="bateraiLevel > 20" class="text-blue-600">🔋 Baterai: {{ bateraiLevel }}%</span>
            <span v-else class="text-red-600 animate-pulse">🔋 Baterai: {{ bateraiLevel }}% (Lemah)</span>
          </div>

          <div :class="['px-4 py-2.5 rounded-xl flex items-center gap-2 font-bold shadow-sm border transition-colors text-sm',
              isAlarmRinging ? 'bg-rose-100 border-rose-300 text-rose-700 animate-pulse' : 'bg-slate-50 border-slate-200 text-slate-500']">
            <span v-if="isAlarmRinging">🚨 Alarm Bunyi</span>
            <span v-else>🔕 Alarm Mati</span>
          </div>
          
          <button @click="kontrolBuzzer('BUZZER_ON')" class="px-4 py-2.5 bg-amber-500 hover:bg-amber-600 text-white font-bold rounded-xl shadow-sm transition-colors text-sm">🔔 Test Alarm</button>
          <button @click="kontrolBuzzer('BUZZER_OFF')" class="px-4 py-2.5 bg-rose-600 hover:bg-rose-700 text-white font-bold rounded-xl shadow-sm transition-colors text-sm">🔕 Matikan</button>
          
          <button @click="toggleSimulation" :class="['px-4 py-2.5 font-bold rounded-xl shadow-sm transition-all text-sm flex items-center gap-2 border', isSimulating ? 'bg-purple-100 text-purple-700 border-purple-300 animate-pulse' : 'bg-white text-slate-700 border-slate-300 hover:bg-slate-50']">
            <span>{{ isSimulating ? '🧪 Menghentikan Simulasi' : '🧪 Mulai Simulasi Data' }}</span>
          </button>
        </div>
      </div>

      <div :class="['mb-6 p-6 rounded-2xl flex items-center justify-between text-white shadow-md transition-all duration-500', 
          currentStatus.includes('Anomali') ? 'bg-red-500 animate-pulse' : (currentStatus.includes('Menunggu') ? 'bg-slate-400' : 'bg-emerald-500')]">
        <div>
          <p class="mb-1 text-sm font-bold tracking-wider uppercase opacity-90">Status Mesin Saat Ini</p>
          <h2 class="text-2xl font-black md:text-3xl">{{ currentStatus }}</h2>
        </div>
        <div class="text-6xl drop-shadow-md">
          <span v-if="currentStatus.includes('Anomali')">⚠️</span>
          <span v-else-if="currentStatus.includes('Menunggu')">⏳</span>
          <span v-else>✅</span>
        </div>
      </div>

      <div class="grid grid-cols-2 gap-4 mb-6 md:grid-cols-3 lg:grid-cols-6">
        <div class="p-4 bg-white border shadow-sm rounded-xl border-slate-200">
          <p class="mb-1 text-xs font-bold text-slate-500">Tegangan</p>
          <p class="text-xl font-black text-slate-800">{{ tegangan }} <span class="text-xs font-medium text-slate-400">V</span></p>
        </div>
        <div class="p-4 bg-white border shadow-sm rounded-xl border-slate-200">
          <p class="mb-1 text-xs font-bold text-slate-500">Kuat Arus</p>
          <p class="text-xl font-black text-slate-800">{{ arus }} <span class="text-xs font-medium text-slate-400">mA</span></p>
        </div>
        <div class="p-4 bg-white border border-blue-200 shadow-sm rounded-xl bg-blue-50/30">
          <p class="mb-1 text-xs font-bold text-blue-600">Daya Listrik</p>
          <p class="text-xl font-black text-blue-900">{{ daya }} <span class="text-xs font-medium text-blue-500">mW</span></p>
        </div>
        <div class="p-4 bg-white border shadow-sm rounded-xl border-slate-200">
          <p class="mb-1 text-xs font-bold text-slate-500">Getaran X</p>
          <p class="text-xl font-black text-slate-800">{{ acc_x }} <span class="text-xs font-medium text-slate-400">m/s²</span></p>
        </div>
        <div class="p-4 bg-white border shadow-sm rounded-xl border-slate-200">
          <p class="mb-1 text-xs font-bold text-slate-500">Getaran Y</p>
          <p class="text-xl font-black text-slate-800">{{ acc_y }} <span class="text-xs font-medium text-slate-400">m/s²</span></p>
        </div>
        <div class="p-4 bg-white border shadow-sm rounded-xl border-slate-200">
          <p class="mb-1 text-xs font-bold text-slate-500">Getaran Z</p>
          <p class="text-xl font-black text-slate-800">{{ acc_z }} <span class="text-xs font-medium text-slate-400">m/s²</span></p>
        </div>
      </div>

      <div class="grid grid-cols-1 gap-6 mb-8 lg:grid-cols-2">
        
        <div class="flex flex-col p-6 bg-white border shadow-sm rounded-2xl border-slate-200">
          <div class="flex items-center justify-between mb-4">
            <h2 class="text-lg font-bold text-slate-800">⚡ Kelistrikan (V, mA, mW)</h2>
            <button @click="downloadCanvas('chartListrik', 'Grafik_Kelistrikan')" class="text-sm px-3 py-1.5 bg-slate-100 hover:bg-slate-200 rounded-lg font-bold text-slate-600 border">⬇️ Unduh</button>
          </div>
          <div class="relative w-full h-[300px] mb-4">
            <canvas id="chartListrik"></canvas>
          </div>
          <div class="flex flex-wrap justify-center gap-2 mt-auto">
            <button @click="toggleLine('listrik', 0)" :class="['px-3 py-1 text-xs font-bold border rounded-lg', visibility.listrik[0] ? 'bg-blue-100 text-blue-700 border-blue-300' : 'bg-slate-50 text-slate-400']">Tegangan</button>
            <button @click="toggleLine('listrik', 1)" :class="['px-3 py-1 text-xs font-bold border rounded-lg', visibility.listrik[1] ? 'bg-emerald-100 text-emerald-700 border-emerald-300' : 'bg-slate-50 text-slate-400']">Arus</button>
            <button @click="toggleLine('listrik', 2)" :class="['px-3 py-1 text-xs font-bold border rounded-lg', visibility.listrik[2] ? 'bg-purple-100 text-purple-700 border-purple-300' : 'bg-slate-50 text-slate-400']">Daya</button>
          </div>
        </div>

        <div class="flex flex-col p-6 bg-white border shadow-sm rounded-2xl border-slate-200">
          <div class="flex items-center justify-between mb-4">
            <h2 class="text-lg font-bold text-slate-800">📳 Mekanik / Getaran (X, Y, Z)</h2>
            <button @click="downloadCanvas('chartMekanik', 'Grafik_Mekanik')" class="text-sm px-3 py-1.5 bg-slate-100 hover:bg-slate-200 rounded-lg font-bold text-slate-600 border">⬇️ Unduh</button>
          </div>
          <div class="relative w-full h-[300px] mb-4">
            <canvas id="chartMekanik"></canvas>
          </div>
          <div class="flex flex-wrap justify-center gap-2 mt-auto">
            <button @click="toggleLine('mekanik', 0)" :class="['px-3 py-1 text-xs font-bold border rounded-lg', visibility.mekanik[0] ? 'bg-rose-100 text-rose-700 border-rose-300' : 'bg-slate-50 text-slate-400']">Sumbu X</button>
            <button @click="toggleLine('mekanik', 1)" :class="['px-3 py-1 text-xs font-bold border rounded-lg', visibility.mekanik[1] ? 'bg-amber-100 text-amber-700 border-amber-300' : 'bg-slate-50 text-slate-400']">Sumbu Y</button>
            <button @click="toggleLine('mekanik', 2)" :class="['px-3 py-1 text-xs font-bold border rounded-lg', visibility.mekanik[2] ? 'bg-indigo-100 text-indigo-700 border-indigo-300' : 'bg-slate-50 text-slate-400']">Sumbu Z</button>
          </div>
        </div>

      </div>

      <div class="bg-white p-6 rounded-2xl shadow-sm border border-slate-200 overflow-hidden flex flex-col h-[300px]">
        <h2 class="mb-4 text-lg font-bold text-slate-800">Log Pendeteksian Langsung</h2>
        <div class="flex-1 pr-2 overflow-y-auto">
          <div class="space-y-3">
            <div v-for="(log, index) in detectionLogs" :key="index" class="flex flex-col gap-2 p-3 border rounded-xl border-slate-100 bg-slate-50/50">
              <div class="flex items-center justify-between">
                <p class="text-xs font-bold text-slate-400">{{ log.waktu }}</p>
                <span :class="['px-2 py-1 rounded-md text-[10px] font-extrabold shadow-sm', log.status.includes('Anomali') ? 'bg-red-100 text-red-600 border-red-200 border' : 'bg-emerald-100 text-emerald-600 border-emerald-200 border']">{{ log.status }}</span>
              </div>
              <p class="flex flex-wrap gap-4 text-xs font-semibold text-slate-600">
                <span>V: {{ log.tegangan }}</span> | <span>I: {{ log.arus }}</span> | <span>P: {{ log.daya }}</span> || <span>X: {{ log.acc_x }}</span> | <span>Y: {{ log.acc_y }}</span> | <span>Z: {{ log.acc_z }}</span>
              </p>
            </div>
            <div v-if="detectionLogs.length === 0" class="mt-4 text-sm text-center text-slate-400">Belum ada data masuk.</div>
          </div>
        </div>
      </div>

    </div>
  </div>
</template>

<script>
import Chart from 'chart.js/auto';
import mqtt from 'mqtt';
import axios from 'axios';
import { markRaw } from 'vue';

// Instance di luar reaktivitas Vue untuk mencegah grafik macet
let chartListrikInstance = null;
let chartMekanikInstance = null;
let mqttClientInstance = null;

export default {
  data() {
    return {
      tegangan: "0.00", arus: "0.00", daya: "0.00",
      acc_x: "0.00", acc_y: "0.00", acc_z: "0.00",
      bateraiLevel: -1, // Variabel indikator baterai
      currentStatus: 'Menunggu data...',
      deviceStatus: 'Mencari sinyal...',
      isAlarmRinging: false,
      alarmTimeout: null,
      detectionLogs: [],
      
      visibility: {
        listrik: [true, true, true], 
        mekanik: [true, true, true]
      },
      
      isSimulating: false,
      simInterval: null
    };
  },
  mounted() {
    this.chartListrik = null;
    this.chartMekanik = null;
    this.mqttClient = null;

    this.initCharts();
    this.fetchInitialData();

    // Koneksi MQTT
    this.mqttClient = markRaw(mqtt.connect('ws://broker.emqx.io:8083/mqtt'));
    
    this.mqttClient.on('connect', () => {
      this.mqttClient.subscribe('piezopro/valen/data');
      this.mqttClient.subscribe('piezopro/valen/status');
      this.mqttClient.subscribe('piezopro/valen/cmd');
    });

    this.mqttClient.on('message', (topic, message) => {
      if (this.isSimulating) return; // Abaikan data asli jika mode simulasi aktif

      if (topic === 'piezopro/valen/status') {
        this.deviceStatus = message.toString();
        return; 
      }
      
      if (topic === 'piezopro/valen/cmd') {
        const cmd = message.toString().trim();
        if (cmd === 'BUZZER_ON') {
          this.isAlarmRinging = true;
          clearTimeout(this.alarmTimeout);
          this.alarmTimeout = setTimeout(() => { this.isAlarmRinging = false; }, 60000);
        } else if (cmd === 'BUZZER_OFF') {
          this.isAlarmRinging = false;
          clearTimeout(this.alarmTimeout);
        }
        return;
      }

      try {
        const data = JSON.parse(message.toString());
        this.processSensorData(data);
      } catch (e) { }
    });
  },
  methods: {
    initCharts() {
      const ctxL = document.getElementById('chartListrik').getContext('2d');
      this.chartListrik = markRaw(new Chart(ctxL, {
        type: 'line',
        data: {
          labels: [],
          datasets: [
            { label: 'Tegangan (V)', borderColor: '#2563eb', backgroundColor: 'rgba(37, 99, 235, 0.1)', data: [], tension: 0.4 },
            { label: 'Arus (mA)', borderColor: '#059669', backgroundColor: 'rgba(5, 150, 105, 0.1)', data: [], tension: 0.4 },
            { label: 'Daya (mW)', borderColor: '#9333ea', backgroundColor: 'rgba(147, 51, 234, 0.1)', data: [], tension: 0.4 }
          ]
        },
        options: { responsive: true, maintainAspectRatio: false, animation: false, plugins: { legend: { display: false } }, elements: { point: { radius: 2 } } }
      }));

      const ctxM = document.getElementById('chartMekanik').getContext('2d');
      this.chartMekanik = markRaw(new Chart(ctxM, {
        type: 'line',
        data: {
          labels: [],
          datasets: [
            { label: 'Sumbu X', borderColor: '#e11d48', backgroundColor: 'rgba(225, 29, 72, 0.1)', data: [], tension: 0.4 },
            { label: 'Sumbu Y', borderColor: '#d97706', backgroundColor: 'rgba(217, 119, 6, 0.1)', data: [], tension: 0.4 },
            { label: 'Sumbu Z', borderColor: '#4f46e5', backgroundColor: 'rgba(79, 70, 229, 0.1)', data: [], tension: 0.4 }
          ]
        },
        options: { responsive: true, maintainAspectRatio: false, animation: false, plugins: { legend: { display: false } }, elements: { point: { radius: 2 } } }
      }));
    },
    
    processSensorData(data) {
      this.tegangan = Number(data.tegangan || 0).toFixed(2);
      this.arus = Number(data.arus || 0).toFixed(2);
      this.daya = Number(data.daya || (data.tegangan * data.arus) || 0).toFixed(2);
      this.acc_x = Number(data.acc_x || 0).toFixed(2);
      this.acc_y = Number(data.acc_y || 0).toFixed(2);
      this.acc_z = Number(data.acc_z || 0).toFixed(2);
      
      // Menangkap nilai baterai jika dikirimkan, abaikan jika tidak ada
      if (data.baterai !== undefined && data.baterai !== null) {
        this.bateraiLevel = data.baterai;
      }
      
      this.currentStatus = data.status || data.status_mesin || 'Normal';
      
      const rawTime = data.waktu || new Date();
      const timeNow = new Date(rawTime).toLocaleTimeString('id-ID', { hour12: false });

      if (this.chartListrik) {
        this.chartListrik.data.labels.push(timeNow);
        this.chartListrik.data.datasets[0].data.push(this.tegangan);
        this.chartListrik.data.datasets[1].data.push(this.arus);
        this.chartListrik.data.datasets[2].data.push(this.daya);
        if (this.chartListrik.data.labels.length > 20) {
          this.chartListrik.data.labels.shift();
          this.chartListrik.data.datasets.forEach(ds => ds.data.shift());
        }
        this.chartListrik.update();
      }

      if (this.chartMekanik) {
        this.chartMekanik.data.labels.push(timeNow);
        this.chartMekanik.data.datasets[0].data.push(this.acc_x);
        this.chartMekanik.data.datasets[1].data.push(this.acc_y);
        this.chartMekanik.data.datasets[2].data.push(this.acc_z);
        if (this.chartMekanik.data.labels.length > 20) {
          this.chartMekanik.data.labels.shift();
          this.chartMekanik.data.datasets.forEach(ds => ds.data.shift());
        }
        this.chartMekanik.update();
      }

      this.detectionLogs.unshift({
        waktu: timeNow,
        tegangan: this.tegangan, arus: this.arus, daya: this.daya,
        acc_x: this.acc_x, acc_y: this.acc_y, acc_z: this.acc_z,
        status: this.currentStatus
      });
      if (this.detectionLogs.length > 30) this.detectionLogs.pop();
    },

    async fetchInitialData() {
      try {
        const response = await axios.get('http://localhost:8000/api/sensor/recent', {
          headers: { Authorization: `Bearer ${localStorage.getItem('token')}` }
        });
        response.data.reverse().forEach(data => this.processSensorData(data));
      } catch (error) { 
        console.error("Gagal menarik data pemanasan Dasbor:", error); 
      }
    },

    toggleLine(type, index) {
      const chart = type === 'listrik' ? this.chartListrik : this.chartMekanik;
      if (!chart) return;

      const isVisible = chart.isDatasetVisible(index);
      if (isVisible) chart.hide(index);
      else chart.show(index);
      
      this.visibility[type][index] = !isVisible;
      chart.update();
    },

    downloadCanvas(canvasId, filename) {
      const canvas = document.getElementById(canvasId);
      const newCanvas = document.createElement('canvas');
      const ctx = newCanvas.getContext('2d');
      newCanvas.width = canvas.width; newCanvas.height = canvas.height;
      ctx.fillStyle = '#FFFFFF'; ctx.fillRect(0, 0, newCanvas.width, newCanvas.height);
      ctx.drawImage(canvas, 0, 0);

      const link = document.createElement('a');
      link.download = `${filename}_${new Date().toISOString().slice(0,10)}.png`;
      link.href = newCanvas.toDataURL('image/png');
      link.click();
    },

    generateDummyData() {
      const v = Math.random() * 0.5 + 1.0;
      const i = Math.random() * 5 + 10;
      const mockData = {
        tegangan: v, arus: i, daya: v * i,
        acc_x: Math.random() * 2 - 1, 
        acc_y: Math.random() * 2 - 1, 
        acc_z: Math.random() * 4 - 2,
        baterai: Math.floor(Math.random() * (100 - 60 + 1)) + 60,
        status: Math.random() > 0.8 ? "Anomali (Simulasi)" : "Normal (Simulasi)",
        waktu: new Date().toISOString()
      };
      
      // Tampilkan di grafik Dasbor
      this.processSensorData(mockData);

      // Pompa data ke MQTT agar ditangkap oleh Database Backend
      if (this.mqttClient && this.mqttClient.connected) {
        this.mqttClient.publish('piezopro/valen/data', JSON.stringify(mockData));
      }
    },

    toggleSimulation() {
      this.isSimulating = !this.isSimulating;
      if (this.isSimulating) {
        this.deviceStatus = "SIMULASI LOKAL";
        this.generateDummyData(); 
        
        this.simInterval = setInterval(() => {
          this.generateDummyData();
        }, 2000); 
      } else {
        clearInterval(this.simInterval);
        this.simInterval = null;
        this.deviceStatus = "Mencari sinyal...";
        this.resetDashboard();
      }
    },

    resetDashboard() {
      this.tegangan = "0.00"; this.arus = "0.00"; this.daya = "0.00";
      this.acc_x = "0.00"; this.acc_y = "0.00"; this.acc_z = "0.00";
      this.bateraiLevel = -1; // Kembalikan indikator baterai ke kondisi putus
      this.currentStatus = 'Menunggu data...';

      if (this.chartListrik) {
        this.chartListrik.data.labels = [];
        this.chartListrik.data.datasets.forEach(ds => ds.data = []);
        this.chartListrik.update();
      }
      if (this.chartMekanik) {
        this.chartMekanik.data.labels = [];
        this.chartMekanik.data.datasets.forEach(ds => ds.data = []);
        this.chartMekanik.update();
      }

      this.detectionLogs = [];
      this.fetchInitialData(); 
    },

    kontrolBuzzer(perintah) {
      if (this.mqttClient && this.mqttClient.connected) {
        this.mqttClient.publish('piezopro/valen/cmd', perintah, { qos: 1, retain: true });
      } else {
        alert("Gagal. MQTT tidak terhubung!");
      }
    }
  },
  beforeUnmount() {
    if (this.mqttClient) this.mqttClient.end();
    if (this.chartListrik) this.chartListrik.destroy();
    if (this.chartMekanik) this.chartMekanik.destroy();
    clearTimeout(this.alarmTimeout);
    clearInterval(this.simInterval);
  }
}
</script>