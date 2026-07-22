<template>
  <div class="flex items-center justify-center h-screen font-sans bg-slate-50">
    <div class="bg-white p-10 rounded-3xl shadow-xl max-w-[450px] w-full border border-slate-100">
      <div class="mb-8 text-center">
        <h2 class="text-2xl font-extrabold text-slate-800">
          Sistem Enterprise
        </h2>
        <p class="mt-1 text-sm text-slate-500"></p>
      </div>

      <div
        v-if="errorMessage"
        class="p-3 mb-5 text-sm font-medium text-center text-white bg-red-500 rounded-lg"
      >
        {{ errorMessage }}
      </div>

      <form @submit.prevent="handleLogin">
        <div class="mb-5">
          <label class="block mb-2 text-sm font-semibold text-slate-700"
            >Alamat Email</label
          >
          <input
            v-model="email"
            type="email"
            required
            placeholder="teknisi@lab.com"
            class="w-full px-4 py-2.5 bg-slate-50 border border-slate-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-indigo-500"
          />
        </div>
        <div class="mb-6">
          <label class="block mb-2 text-sm font-semibold text-slate-700"
            >Kata Sandi</label
          >
          <input
            v-model="password"
            type="password"
            required
            placeholder="••••••••"
            class="w-full px-4 py-2.5 bg-slate-50 border border-slate-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-indigo-500"
          />
        </div>
        <button
          type="submit"
          :disabled="isLoading"
          class="w-full py-3 font-bold text-white transition duration-300 bg-indigo-600 rounded-lg shadow-md hover:bg-indigo-700 disabled:bg-indigo-400"
        >
          {{ isLoading ? "Memverifikasi..." : "Masuk" }}
        </button>
        <p class="mt-6 text-sm font-medium text-center text-slate-500">
          Belum punya akun?
          <router-link
            to="/register"
            class="font-bold text-indigo-600 hover:underline"
            >Daftar sekarang</router-link
          >
        </p>
      </form>
    </div>
  </div>
</template>

<script>
import axios from "axios";

export default {
  data() {
    return {
      email: "",
      password: "",
      errorMessage: "",
      isLoading: false,
    };
  },
  methods: {
    async handleLogin() {
      this.isLoading = true;
      this.errorMessage = "";
      try {
        const response = await axios.post("http://localhost:8000/api/login", {
          email: this.email,
          password: this.password,
        });

        // Simpan token, username, dan ROLE ke brankas browser
        localStorage.setItem("token", response.data.access_token);
        localStorage.setItem("username", response.data.username);
        localStorage.setItem("role", response.data.role); 

        // Arahkan berdasarkan peran
        if (
          response.data.role === "admin" ||
          response.data.role === "teknisi"
        ) {
          this.$router.push("/dashboard");
        } else {
          this.$router.push("/welcome"); 
        }
      } catch (error) {
        if (error.response && error.response.status === 401) {
          this.errorMessage = "Email atau sandi salah!";
        } else {
          this.errorMessage = "Server backend tidak merespons.";
        }
      } finally {
        this.isLoading = false;
      }
    },
  },
};
</script>
