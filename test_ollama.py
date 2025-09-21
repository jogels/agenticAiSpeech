import requests
import json
import sys

def test_ollama_connection():
    """Menguji koneksi ke server Ollama"""
    try:
        response = requests.get("http://localhost:11434/api/tags")
        if response.status_code == 200:
            print("✅ Koneksi ke Ollama berhasil!")
            models = response.json().get("models", [])
            if models:
                print(f"📚 Model yang tersedia: {', '.join([m['name'] for m in models])}")
            else:
                print("⚠️ Tidak ada model yang tersedia. Gunakan 'ollama pull <model_name>' untuk mengunduh model.")
            return True
        else:
            print(f"❌ Gagal terhubung ke Ollama. Status code: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error saat menghubungi Ollama: {str(e)}")
        return False

def test_ollama_version():
    """Mendapatkan versi Ollama dari API"""
    try:
        response = requests.get("http://localhost:11434/api/version")
        if response.status_code == 200:
            version = response.json().get("version", "unknown")
            print(f"📌 Versi Ollama: {version}")
            return version
        else:
            print(f"❌ Gagal mendapatkan versi Ollama. Status code: {response.status_code}")
            return None
    except Exception as e:
        print(f"❌ Error saat mendapatkan versi Ollama: {str(e)}")
        return None

def run_simple_prompt():
    """Menjalankan prompt sederhana menggunakan model default"""
    try:
        # Cek model yang tersedia
        response = requests.get("http://localhost:11434/api/tags")
        models = response.json().get("models", [])
        
        if not models:
            print("⚠️ Tidak ada model yang tersedia untuk dijalankan.")
            print("💡 Silakan unduh model dengan perintah: ollama pull mistral")
            return False
        
        # Gunakan model pertama yang tersedia
        model_name = models[0]['name']
        print(f"🤖 Menggunakan model: {model_name}")
        
        # Kirim prompt sederhana
        prompt = "Jelaskan apa itu Ollama dalam satu kalimat."
        print(f"\n📝 Prompt: {prompt}")
        
        payload = {
            "model": model_name,
            "prompt": prompt,
            "stream": False
        }
        
        response = requests.post("http://localhost:11434/api/generate", json=payload)
        if response.status_code == 200:
            result = response.json()
            print(f"\n🔍 Respons: {result.get('response', 'Tidak ada respons')}")
            return True
        else:
            print(f"❌ Gagal menjalankan prompt. Status code: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error saat menjalankan prompt: {str(e)}")
        return False

def main():
    print("="*50)
    print("🔍 PENGUJIAN OLLAMA 🔍")
    print("="*50)
    
    # Uji koneksi ke Ollama
    connection_ok = test_ollama_connection()
    if not connection_ok:
        print("\n❌ Ollama tidak berjalan atau tidak dapat diakses.")
        print("💡 Pastikan Ollama sudah dijalankan dengan perintah:")
        print("   - Windows: Jalankan aplikasi 'Ollama' dari Start Menu")
        print("   - Atau cek apakah proses Ollama berjalan dengan 'Get-Process -Name *ollama*'")
        sys.exit(1)
    
    # Dapatkan versi Ollama
    test_ollama_version()
    
    # Coba jalankan prompt sederhana jika ada model
    print("\n" + "-"*50)
    print("🧪 Menguji Prompt Sederhana")
    print("-"*50)
    run_simple_prompt()
    
    print("\n" + "="*50)
    print("✅ PENGUJIAN SELESAI")
    print("="*50)
    print("\n💡 Petunjuk penggunaan Ollama dari terminal:")
    print("1. Melihat versi: ollama -v")
    print("2. Melihat daftar model: ollama list")
    print("3. Mengunduh model: ollama pull <nama_model>")
    print("4. Menjalankan model: ollama run <nama_model>")
    print("\n💡 Untuk menggunakan kode Python yang telah dibuat sebelumnya:")
    print("   Jalankan file 'test.py' yang berisi implementasi OllamaAgent")

if __name__ == "__main__":
    main()