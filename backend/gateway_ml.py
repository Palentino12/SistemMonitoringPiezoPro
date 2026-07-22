import warnings
warnings.filterwarnings("ignore", category=UserWarning)
import paho.mqtt.client as mqtt
from paho.mqtt.client import CallbackAPIVersion
import json
import joblib
import numpy as np
import random
import requests

# 1. MEMUAT MODEL RANDOM FOREST
NAMA_MODEL = "model_piezo_rf.pkl"

try:
    rf_model = joblib.load(NAMA_MODEL)
    print(f"\n[OK] Otak AI '{NAMA_MODEL}' Berhasil Dimuat Semesta!")
except Exception as e:
    print(f"\n[ERROR] Gagal memuat file {NAMA_MODEL}. Periksa letak filenya! \nDetail: {e}")
    exit()

# Kamus konversi hasil prediksi berdasarkan dataset skripsi
KAMUS_STATUS = {
    0: "Normal",
    1: "Anomali"
}

TOPIK_RAW = "piezopro/valen/raw"
TOPIK_DATA = "piezopro/valen/data"
TOPIK_CMD = "piezopro/valen/cmd" 

anomali_beruntun = 0
# pengiriman data adalah tiap 2 detik, 10x berturut = ~20 Detik konstan anomali
BATAS_ANOMALI = 10

# 2. LOGIKA KONEKSI & CALLBACK MQTT
def on_connect(client, userdata, flags, rc, properties=None):
    if rc == 0:
        print("[INFO] AI Gateway Sukses Terhubung ke HiveMQ Public Broker!")
        # Mendengarkan topik data mentah (raw) yang dikirim oleh Arduino Mega
        client.subscribe(TOPIK_RAW)
        print(f"[INFO] Menunggu kiriman data sensor fisik dari ubin pada topik '{TOPIK_RAW}'...\n")
    else:
        print(f"[ERROR] Gagal terhubung ke broker HiveMQ, kode status: {rc}")

def on_message(client, userdata, msg):
    global anomali_beruntun
    try:
        # a. Ekstraksi paket data JSON mentah dari hardware
        payload_mentah = msg.payload.decode()
        data_mentah = json.loads(payload_mentah)
        
        v = data_mentah["tegangan"]
        i = data_mentah["arus"]
        x = data_mentah["acc_x"]
        y = data_mentah["acc_y"]
        z = data_mentah["acc_z"]
        bat = data_mentah.get("baterai", -1) # Tarik data baterai, default -1 jika tidak ada

        # b. Susun urutan fitur (2 parameter listrik, 3 parameter mekanik)
        fitur_matriks = np.array([[v, i, x, y, z]])

        # c. Klasifikasi otomatis menggunakan Random Forest
        prediksi_kelas = rf_model.predict(fitur_matriks)[0]
        status_teks = KAMUS_STATUS.get(prediksi_kelas, "Anomali: Pola Tidak Dikenal")

        # --- LOGIKA TRIGGER BUZZER CERDAS ---
        if prediksi_kelas == 1:
            anomali_beruntun += 1
            if anomali_beruntun >= BATAS_ANOMALI:
                client.publish(TOPIK_CMD, "BUZZER_ON", qos=1, retain=True)
                print("\n⚠️ [ALARM] ANOMALI KONSTAN TERDETEKSI! Memicu Buzzer...")
                anomali_beruntun = 0
        else:
            anomali_beruntun = 0 # Reset hitungan jika alat kembali normal

        # d. Kemas kembali data yang sudah dianalisis untuk konsumsi Dasbor & DB
        payload_final = {
            "tegangan": v,
            "arus": i,
            "daya": round(v * i, 2), # Daya (mW)
            "acc_x": x, 
            "acc_y": y, 
            "acc_z": z,
            "status": status_teks,
            "baterai": bat 
        }

        # e. Siarkan hasil akhir ke topik utama untuk website dan database
        client.publish(TOPIK_DATA, json.dumps(payload_final))
        print(f"[PROSES AI] Prediksi: {status_teks} | V: {v}V, I: {i}mA, Z: {z}m/s² | Bat: {bat}%")

        try:
            # Ganti URL ini sesuai dengan Endpoint API Simpan Data di FastAPI Anda
            requests.post("http://localhost:8000/api/sensor/store", json=payload_final)
        except Exception as api_err:
            print(f"[DB WARN] Gagal menyimpan ke Database Backend: {api_err}")

    except KeyError as ke:
        print(f"[WARN] Struktur JSON Arduino Mega tidak lengkap! Kehilangan kunci: {ke}")
    except Exception as e:
        print(f"[ERROR] Gagal memproses komputasi algoritma: {e}")

# 3. EKSEKUSI UTAMA GATEWAY
# Client ID unik menggunakan angka acak agar tidak clashing di broker publik
random_id = f"AI_Gateway_Valen_{random.randint(1000, 9999)}"

gateway_client = mqtt.Client(callback_api_version=CallbackAPIVersion.VERSION2, client_id=random_id)
gateway_client.on_connect = on_connect
gateway_client.on_message = on_message

try:
    gateway_client.connect("broker.emqx.io", 1883, 60)
    gateway_client.loop_forever()
except Exception as e:
    print(f"[ERROR] Gagal tersambung ke HiveMQ Cloud Broker!\nDetail: {e}")