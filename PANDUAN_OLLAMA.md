# Panduan Menggunakan Ollama dengan Kecepatan Optimal

## Daftar Isi
1. [Pendahuluan](#pendahuluan)
2. [Cara Menjalankan AI](#cara-menjalankan-ai)
3. [Parameter Kecepatan](#parameter-kecepatan)
4. [Tips Optimasi](#tips-optimasi)
5. [Troubleshooting](#troubleshooting)

## Pendahuluan

Ollama adalah platform AI lokal yang memungkinkan Anda menjalankan model bahasa besar (LLM) di komputer Anda sendiri. Panduan ini akan menjelaskan cara mengoptimalkan kecepatan respons Ollama.

## Cara Menjalankan AI

Ada dua cara untuk menjalankan AI dengan Ollama:

### 1. Menggunakan Script Standar

```bash
python jalankan_ai.py
```

Script ini menggunakan konfigurasi default Ollama.

### 2. Menggunakan Script Versi Cepat

```bash
python jalankan_ai_cepat.py
```

Script ini menggunakan parameter yang dioptimalkan untuk kecepatan respons.

## Parameter Kecepatan

Berikut adalah parameter yang dapat diatur untuk mengoptimalkan kecepatan Ollama:

| Parameter | Deskripsi | Nilai Default | Nilai Cepat |
|-----------|-----------|---------------|-------------|
| `num_ctx` | Jumlah token konteks | 4096 | 2048 |
| `num_gpu` | Jumlah GPU yang digunakan | 1 | 1 |
| `num_thread` | Jumlah thread CPU | 4 | 8 |
| `temperature` | Suhu sampling (kreativitas) | 0.8 | 0.5 |
| `top_p` | Top-p sampling | 0.9 | 0.7 |
| `top_k` | Top-k sampling | 40 | 20 |
| `repeat_penalty` | Penalti pengulangan | 1.1 | 1.1 |
| `seed` | Seed untuk generasi | 0 | 42 |

## Tips Optimasi

1. **Kurangi Konteks**: Nilai `num_ctx` yang lebih kecil akan mempercepat respons tetapi mengurangi "memori" model.

2. **Tingkatkan Thread**: Jika CPU Anda memiliki banyak core, tingkatkan `num_thread` untuk pemrosesan paralel yang lebih baik.

3. **Turunkan Temperature**: Nilai `temperature` yang lebih rendah membuat respons lebih deterministik dan biasanya lebih cepat.

4. **Gunakan Model Lebih Kecil**: Model yang lebih kecil seperti `mistral:7b` lebih cepat daripada model yang lebih besar seperti `llama3:70b`.

5. **Aktifkan GPU**: Jika Anda memiliki GPU yang kompatibel, pastikan Ollama menggunakannya dengan mengatur `num_gpu` ke 1 atau lebih.

## Menggunakan Server Ollama Langsung

Jika Anda ingin menggunakan server Ollama secara langsung tanpa melalui script Python, Anda dapat menggunakan API Ollama:

```bash
curl -X POST http://localhost:11434/api/generate -d '{
  "model": "mistral",
  "prompt": "Halo, apa kabar?",
  "options": {
    "num_ctx": 2048,
    "num_thread": 8,
    "temperature": 0.5
  }
}'
```

## Troubleshooting

1. **Respons Lambat**: Coba kurangi `num_ctx` dan `temperature`.

2. **Error Kehabisan Memori**: Kurangi `num_ctx` atau gunakan model yang lebih kecil.

3. **CPU Usage Tinggi**: Kurangi `num_thread` jika CPU Anda terlalu panas atau komputer menjadi lambat.

4. **Kualitas Respons Menurun**: Jika respons terlalu pendek atau kurang berkualitas, coba tingkatkan `temperature` dan `top_p`.

---

Dengan mengikuti panduan ini, Anda dapat mengoptimalkan kecepatan respons Ollama sambil tetap mempertahankan kualitas output yang baik.