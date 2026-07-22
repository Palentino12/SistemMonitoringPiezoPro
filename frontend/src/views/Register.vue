<template>
  <div
    class="flex items-center justify-center w-full h-screen font-sans bg-slate-50"
  >
    <div class="bg-white p-10 rounded-3xl shadow-xl max-w-[450px] w-full border border-slate-100">
      <div class="mb-8 text-center">
        <h2 class="text-2xl font-extrabold text-slate-800">Daftar Akun Baru</h2>
        <p class="mt-1 text-sm text-slate-500">
          Sistem Enterprise Piezoelektrik
        </p>
      </div>

      <div
        v-if="errorMessage"
        class="p-3 mb-5 text-sm font-semibold text-center text-white bg-red-500 shadow-sm rounded-xl"
      >
        {{ errorMessage }}
      </div>
      <div
        v-if="successMessage"
        class="p-3 mb-5 text-sm font-semibold text-center text-white shadow-sm rounded-xl bg-emerald-500"
      >
        {{ successMessage }}
      </div>

      <form @submit.prevent="handleRegister">
        <div class="mb-4">
          <label class="block mb-2 text-sm font-bold text-slate-700"
            >Nama Lengkap</label
          >
          <input
            v-model="username"
            type="text"
            required
            placeholder="Cth: Budi Santoso"
            class="w-full px-4 py-3 transition border bg-slate-50 border-slate-300 rounded-xl focus:outline-none focus:ring-2 focus:ring-indigo-500"
          />
        </div>
        <div class="mb-4">
          <label class="block mb-2 text-sm font-bold text-slate-700"
            >Alamat Email</label
          >
          <input
            v-model="email"
            type="email"
            required
            placeholder="teknisi@lab.com"
            class="w-full px-4 py-3 transition border bg-slate-50 border-slate-300 rounded-xl focus:outline-none focus:ring-2 focus:ring-indigo-500"
          />
        </div>
        <div class="mb-6">
          <label class="block mb-2 text-sm font-bold text-slate-700"
            >Kata Sandi</label
          >
          <input
            v-model="password"
            type="password"
            required
            placeholder="••••••••"
            class="w-full px-4 py-3 transition border bg-slate-50 border-slate-300 rounded-xl focus:outline-none focus:ring-2 focus:ring-indigo-500"
          />
        </div>
        <button
          type="submit"
          :disabled="isLoading"
          class="w-full bg-indigo-600 text-white font-bold py-3.5 rounded-xl hover:bg-indigo-700 transition duration-300 shadow-md disabled:opacity-60 disabled:cursor-not-allowed"
        >
          {{ isLoading ? "Memproses..." : "Daftar Sekarang" }}
        </button>

        <p class="mt-6 text-sm font-medium text-center text-slate-500">
          Sudah punya akun?
          <router-link
            to="/login"
            class="font-bold text-indigo-600 hover:underline"
            >Masuk di sini</router-link
          >
        </p>
      </form>
    </div>
  </div>
</template>

<script>
import axios from "axios";

export default {
  name: "Register",
  data() {
    return {
      username: "",
      email: "",
      password: "",
      errorMessage: "",
      successMessage: "",
      isLoading: false,
    };
  },
  methods: {
    async handleRegister() {
      this.isLoading = true;
      this.errorMessage = "";
      this.successMessage = "";

      try {
        const response = await axios.post(
          "http://localhost:8000/api/register",
          {
            username: this.username,
            email: this.email,
            password: this.password,
          },
        );

        this.successMessage = "Registrasi berhasil! Mengalihkan ke Login...";

        // Memberi jeda 2 detik agar pesan sukses terbaca, lalu otomatis pindah ke halaman login
        setTimeout(() => {
          this.$router.push("/login");
        }, 2000);
      } catch (error) {
        if (error.response && error.response.status === 400) {
          this.errorMessage = "Pendaftaran gagal: Email sudah terdaftar!";
        } else {
          this.errorMessage = "Gagal terhubung ke Server Backend.";
        }
      } finally {
        this.isLoading = false;
      }
    },
  },
};
</script>
