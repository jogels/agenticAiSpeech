# 🤗 Panduan Menggunakan Hugging Face API

## 📋 Langkah-langkah Mendapatkan Token Hugging Face

### 1. **Buat Akun Hugging Face**
- Kunjungi: https://huggingface.co/
- Klik "Sign Up" dan buat akun (gratis)
- Verifikasi email Anda

### 2. **Dapatkan Access Token**
- Login ke akun Hugging Face
- Kunjungi: https://huggingface.co/settings/tokens
- Klik "New token"
- Pilih permission "Read" (cukup untuk inference)
- Beri nama token (misal: "python-ai-agent")
- Klik "Generate a token"
- **COPY TOKEN** dan simpan dengan aman

### 3. **Konfigurasi Token di Script**
- Buka file `config.py`
- Ganti `"your_huggingface_token_here"` dengan token Anda
- Simpan file

### 4. **Jalankan Script**
```bash
python jalankan_ai_cepat.py
```
- Pilih opsi `4` untuk Hugging Face API
- Script akan otomatis menggunakan token dari `config.py`

## 🔧 Model yang Tersedia

### **Zephyr Models** (Recommended)
- `HuggingFaceH4/zephyr-7b-alpha` - Cerdas, responsif (default)
- `HuggingFaceH4/zephyr-7b-beta` - Lebih cerdas, versi terbaru

### **DialoGPT Models** (Legacy)
- `microsoft/DialoGPT-small` - Cepat, ringan
- `microsoft/DialoGPT-medium` - Seimbang
- `microsoft/DialoGPT-large` - Lebih cerdas, lambat

### **BlenderBot Models** (Legacy)
- `facebook/blenderbot-400M-distill` - Cepat
- `facebook/blenderbot-1B-distill` - Lebih cerdas

## ⚠️ **Penting!**

1. **JANGAN** share token Anda dengan siapa pun
2. **JANGAN** commit file `config.py` ke repository public
3. Token Hugging Face **GRATIS** untuk penggunaan normal
4. Ada limit rate, tapi cukup untuk testing

## 🚀 **Keuntungan Hugging Face API**

- ✅ **Gratis** untuk penggunaan normal
- ✅ **Tidak perlu install** model lokal
- ✅ **Akses ke model terbaru**
- ✅ **Koneksi internet** yang stabil
- ✅ **Mudah dikonfigurasi**

## 🔍 **Troubleshooting**

### Error: "API Key tidak ditemukan"
- Pastikan file `config.py` ada
- Pastikan token sudah dimasukkan dengan benar
- Pastikan tidak ada spasi ekstra

### Error: "401 Unauthorized"
- Token mungkin salah atau expired
- Buat token baru di Hugging Face
- Update token di `config.py`

### Error: "Model tidak tersedia"
- Model mungkin sedang loading
- Coba model lain yang tersedia
- Tunggu beberapa menit dan coba lagi

## 📞 **Bantuan**

Jika mengalami masalah:
1. Cek koneksi internet
2. Verifikasi token di https://huggingface.co/settings/tokens
3. Coba model yang berbeda
4. Restart script
