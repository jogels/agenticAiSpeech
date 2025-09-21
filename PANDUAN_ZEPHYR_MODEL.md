# 🤗 Panduan Menggunakan Zephyr Model di Hugging Face

## 📋 Model Zephyr yang Tersedia

### **HuggingFaceH4/zephyr-7b-alpha** (Default)
- **Ukuran**: 7B parameter
- **Format**: Chat model dengan format khusus
- **Keunggulan**: Cerdas, responsif, dan mudah digunakan
- **Gratis**: Ya, dengan Hugging Face token

### **HuggingFaceH4/zephyr-7b-beta** (Alternatif)
- **Ukuran**: 7B parameter
- **Format**: Chat model yang lebih baru
- **Keunggulan**: Peningkatan performa dari alpha
- **Gratis**: Ya, dengan Hugging Face token

## 🔧 **Format Chat Zephyr**

Model Zephyr menggunakan format chat khusus:

```
<|system|>
Kamu adalah asisten AI yang membantu.
</s>
<|user|>
Halo, bagaimana kabar?
</s>
<|assistant|>
```

## ⚡ **Keuntungan Model Zephyr**

- ✅ **GRATIS** dengan Hugging Face token
- ✅ **Cerdas** - 7B parameter
- ✅ **Responsif** - Optimized untuk chat
- ✅ **Mudah digunakan** - Format chat yang jelas
- ✅ **Stabil** - Model yang sudah teruji

## 🆚 **Perbandingan dengan Model Lain**

| Model | Ukuran | Kecepatan | Kecerdasan | Stabilitas |
|-------|--------|-----------|------------|------------|
| **Zephyr-7b-alpha** | 7B | ⚡⚡⚡ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| DialoGPT-medium | 345M | ⚡⚡⚡⚡ | ⭐⭐ | ⭐⭐⭐ |
| BlenderBot-400M | 400M | ⚡⚡⚡⚡ | ⭐⭐ | ⭐⭐ |

## 🔍 **Troubleshooting Zephyr Model**

### Error: "Model tidak ditemukan"
- Pastikan nama model benar: `HuggingFaceH4/zephyr-7b-alpha`
- Cek koneksi internet
- Verifikasi API key

### Error: "Model sedang loading"
- Model mungkin sedang di-load untuk pertama kali
- Tunggu 1-2 menit dan coba lagi
- Normal untuk model besar seperti Zephyr

### Error: "Rate limit"
- Hugging Face memiliki rate limit
- Tunggu sebentar dan coba lagi
- Atau gunakan server lokal sebagai fallback

### Error: "API key tidak valid"
- Pastikan token Hugging Face benar
- Cek di https://huggingface.co/settings/tokens
- Buat token baru jika perlu

## 🚀 **Cara Menggunakan**

### 1. **Konfigurasi Token**
```python
# Di file config.py
HUGGINGFACE_API_KEY = "hf_your_token_here"
```

### 2. **Jalankan Script**
```bash
python jalankan_ai_cepat.py
```

### 3. **Pilih Provider**
- Pilih opsi `4` untuk Hugging Face API
- Script akan otomatis menggunakan Zephyr model

### 4. **Mulai Chatting**
- Ketik pertanyaan Anda
- AI akan merespons dengan format chat yang jelas

## 📊 **Parameter Optimal untuk Zephyr**

```python
parameters = {
    "max_new_tokens": 200,      # Maksimal token baru
    "temperature": 0.7,         # Kreativitas (0.1-1.0)
    "top_p": 0.9,              # Nucleus sampling
    "do_sample": True,          # Enable sampling
    "repetition_penalty": 1.1,  # Penalti pengulangan
    "stop": ["</s>", "<|user|>", "<|system|>"]  # Stop tokens
}
```

## 💡 **Tips Penggunaan**

1. **Gunakan format chat yang jelas**
   - System prompt untuk konteks
   - User message untuk pertanyaan
   - Assistant response untuk jawaban

2. **Atur parameter sesuai kebutuhan**
   - Temperature tinggi = lebih kreatif
   - Temperature rendah = lebih konsisten

3. **Gunakan stop tokens**
   - Mencegah model melanjutkan ke role lain
   - Memastikan respons yang bersih

## 🔗 **Link Penting**

- **Model Page**: https://huggingface.co/HuggingFaceH4/zephyr-7b-alpha
- **API Docs**: https://huggingface.co/docs/api-inference
- **Token Settings**: https://huggingface.co/settings/tokens

## 📞 **Bantuan**

Jika mengalami masalah:
1. Cek koneksi internet
2. Verifikasi API key
3. Coba model lain jika Zephyr tidak tersedia
4. Gunakan server lokal sebagai fallback
