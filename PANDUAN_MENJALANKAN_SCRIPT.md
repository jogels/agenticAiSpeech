# Panduan Menjalankan Script AI Ollama

## Masalah Umum dan Solusi

### 1. Tidak Bisa Menjalankan Script dengan Perintah `$ python D:\python\jalankan_ai_cepat.py`

Jika Anda mengalami masalah saat menjalankan script dengan perintah `$ python D:\python\jalankan_ai_cepat.py`, berikut adalah beberapa solusi:

#### Solusi 1: Hapus Simbol `$`

Simbol `$` biasanya menunjukkan prompt terminal dan bukan bagian dari perintah. Coba jalankan tanpa simbol `$`:

```
python D:\python\jalankan_ai_cepat.py
```

#### Solusi 2: Gunakan Tanda Kutip untuk Path

Jika path mengandung spasi atau karakter khusus, gunakan tanda kutip:

```
python "D:\python\jalankan_ai_cepat.py"
```

#### Solusi 3: Navigasi ke Direktori Terlebih Dahulu

Navigasi ke direktori yang berisi script, lalu jalankan:

```
cd D:\python
python jalankan_ai_cepat.py
```

#### Solusi 4: Gunakan Path Relatif

Jika Anda sudah berada di direktori `D:\python`, cukup gunakan:

```
python jalankan_ai_cepat.py
```

### 2. Masalah dengan Server Ollama

#### Pastikan Server Ollama Berjalan

Sebelum menjalankan script, pastikan server Ollama berjalan:

1. Buka Command Prompt atau PowerShell baru
2. Jalankan perintah: `ollama serve`
3. Biarkan jendela ini tetap terbuka
4. Buka jendela terminal baru untuk menjalankan script

#### Periksa Koneksi ke Server Ollama

Pastikan server Ollama dapat diakses:

```
curl http://localhost:11434/api/tags
```

Jika berhasil, Anda akan melihat daftar model yang tersedia.

### 3. Masalah dengan Python dan Dependensi

#### Periksa Instalasi Python

Pastikan Python terinstal dengan benar:

```
python --version
```

#### Instal Dependensi yang Diperlukan

Instal modul requests yang diperlukan:

```
pip install requests
```

#### Periksa Import OllamaAgent

Jalankan script berikut untuk memeriksa apakah OllamaAgent dapat diimpor:

```
python D:\python\check_import.py
```

### 4. Masalah dengan Model Ollama

#### Pastikan Model Tersedia

Pastikan Anda telah mengunduh model yang diperlukan:

```
ollama list
```

Jika model tidak tersedia, unduh terlebih dahulu:

```
ollama pull mistral:latest
```

## Cara Menjalankan Script dengan Benar

### Opsi 1: Script Standar

```
python D:\python\jalankan_ai.py
```

### Opsi 2: Script Versi Cepat

```
python D:\python\jalankan_ai_cepat.py
```

### Opsi 3: Script dengan Konfigurasi

```
python D:\python\jalankan_ai_konfigurasi.py
```

## Jika Semua Solusi Tidak Berhasil

1. Restart komputer Anda
2. Pastikan Ollama terinstal dengan benar
3. Periksa log error untuk informasi lebih lanjut
4. Coba gunakan versi Python yang berbeda jika tersedia

---

Jika Anda masih mengalami masalah, silakan berikan pesan error yang muncul untuk bantuan lebih lanjut.