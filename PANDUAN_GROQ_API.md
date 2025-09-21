# 🚀 Panduan Menggunakan Groq API (GRATIS & CEPAT)

## 📋 Langkah-langkah Mendapatkan Groq API Key

### 1. **Buat Akun Groq (GRATIS)**
- Kunjungi: https://console.groq.com/
- Klik "Sign Up" 
- Login dengan Google atau GitHub (lebih mudah)
- Verifikasi email jika diperlukan

### 2. **Dapatkan API Key**
- Setelah login, klik "API Keys" di menu kiri
- Klik "Create API Key"
- Beri nama key (misal: "python-ai-agent")
- Klik "Create Key"
- **COPY API KEY** dan simpan dengan aman

### 3. **Konfigurasi di Script**
- Buka file `config.py`
- Ganti `"your_groq_api_key_here"` dengan API key Anda
- Simpan file

### 4. **Jalankan Script**
```bash
python jalankan_ai_cepat.py
```
- Pilih opsi `3` untuk Groq API
- Script akan otomatis menggunakan API key dari `config.py`

## 🔧 Model yang Tersedia di Groq

### **Llama 3.2 Models** (Recommended)
- `llama3-8b-8192` - Cepat, cerdas (default)
- `llama3-70b-8192` - Sangat cerdas, lebih lambat

### **Mixtral Models**
- `mixtral-8x7b-32768` - Sangat cerdas, cepat

### **Gemma Models**
- `gemma2-9b-it` - Ringan, cepat

## ⚡ **Keuntungan Groq API**

- ✅ **GRATIS** untuk penggunaan normal
- ✅ **SANGAT CEPAT** - 10x lebih cepat dari OpenAI
- ✅ **Tidak perlu install** model lokal
- ✅ **Akses ke model terbaru** (Llama 3.2, Mixtral)
- ✅ **Rate limit tinggi** - 30 requests/detik
- ✅ **Mudah dikonfigurasi**

## 🆚 **Perbandingan dengan Provider Lain**

| Provider | Kecepatan | Biaya | Model | Stabilitas |
|----------|-----------|-------|-------|------------|
| **Groq** | ⚡⚡⚡ | GRATIS | Llama 3.2 | ⭐⭐⭐⭐⭐ |
| OpenAI | ⚡⚡ | Berbayar | GPT-4 | ⭐⭐⭐⭐⭐ |
| Hugging Face | ⚡ | GRATIS | Bervariasi | ⭐⭐ |
| Server Lokal | ⚡ | GRATIS | Ollama | ⭐⭐⭐ |

## 🔍 **Troubleshooting**

### Error: "API Key tidak ditemukan"
- Pastikan file `config.py` ada
- Pastikan API key sudah dimasukkan dengan benar
- Pastikan tidak ada spasi ekstra

### Error: "401 Unauthorized"
- API key mungkin salah atau expired
- Buat API key baru di Groq Console
- Update API key di `config.py`

### Error: "Rate limit"
- Groq memiliki rate limit 30 requests/detik
- Tunggu sebentar dan coba lagi
- Atau gunakan server lokal sebagai fallback

## 📊 **Limit dan Kuota**

- **Rate Limit**: 30 requests per detik
- **Monthly Limit**: 14,400 requests (gratis)
- **Model Access**: Semua model tersedia
- **Response Time**: < 1 detik (sangat cepat!)

## 🎯 **Rekomendasi**

**Untuk penggunaan sehari-hari:**
1. **Groq API** - Tercepat dan gratis
2. **Server Lokal** - Jika tidak ada internet
3. **OpenAI API** - Jika butuh GPT-4

## 📞 **Bantuan**

Jika mengalami masalah:
1. Cek koneksi internet
2. Verifikasi API key di https://console.groq.com/keys
3. Coba model yang berbeda
4. Restart script

## 🔗 **Link Penting**

- **Groq Console**: https://console.groq.com/
- **API Keys**: https://console.groq.com/keys
- **Dokumentasi**: https://console.groq.com/docs
- **Model List**: https://console.groq.com/docs/models
