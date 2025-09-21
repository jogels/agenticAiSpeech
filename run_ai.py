import sys
import os

# Pastikan requests sudah terinstal
try:
    import requests
except ImportError:
    print("Menginstal modul requests...")
    os.system("pip install requests")
    import requests

# Import OllamaAgent dari file test.py
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
try:
    from test import OllamaAgent
    print("✅ Import OllamaAgent berhasil!")
except Exception as e:
    print(f"❌ Error saat import OllamaAgent: {str(e)}")
    print("Pastikan file test.py ada di direktori yang sama.")
    sys.exit(1)

def main():
    print("="*50)
    print("🚀 MENJALANKAN AI AGENT DENGAN OLLAMA 🚀")
    print("="*50)
    
    # Cek apakah Ollama berjalan
    try:
        response = requests.get("http://localhost:11434/api/tags")
        if response.status_code != 200:
            print("❌ Ollama tidak berjalan. Pastikan server Ollama sudah dijalankan.")
            print("   Jalankan 'ollama serve' di terminal terpisah.")
            return
    except Exception as e:
        print(f"❌ Error saat menghubungi Ollama: {str(e)}")
        print("Pastikan Ollama berjalan di http://localhost:11434")
        print("Jalankan 'ollama serve' di terminal terpisah.")
        return
    
    # Dapatkan daftar model yang tersedia
    try:
        models = response.json().get("models", [])
        if not models:
            print("⚠️ Tidak ada model yang tersedia. Gunakan 'ollama pull mistral' untuk mengunduh model.")
            return
    except Exception as e:
        print(f"❌ Error saat mendapatkan daftar model: {str(e)}")
        return
    
    # Tampilkan model yang tersedia
    print("📚 Model yang tersedia:")
    for i, model in enumerate(models, 1):
        print(f"  {i}. {model['name']}")
    
    # Pilih model
    model_name = models[0]['name']  # Default: model pertama
    print(f"\n🔍 Menggunakan model: {model_name}")
    
    # Pilih mode konfigurasi
    print("\n⚙️ Pilih mode konfigurasi:")
    print("  1. Default (seimbang antara kualitas dan kecepatan)")
    print("  2. Fast (kecepatan maksimal)")
    print("  3. Quality (kualitas maksimal, lebih lambat)")
    
    config_choice = input("\nPilihan [1-3, default=2]: ").strip() or "2"
    
    # Konfigurasi berdasarkan pilihan
    if config_choice == "1":  # Default
        options = {
            "num_ctx": 4096,      # Konteks yang lebih besar
            "num_gpu": 1,        # Gunakan 1 GPU
            "num_thread": 4,     # Gunakan 4 thread CPU
            "temperature": 0.7,   # Suhu yang lebih rendah untuk respons lebih deterministik
            "top_p": 0.9,        # Top-p sampling
            "top_k": 40,         # Top-k sampling
            "repeat_penalty": 1.1 # Penalti pengulangan
        }
        print("\n🔄 Menggunakan konfigurasi DEFAULT...")
    elif config_choice == "3":  # Quality
        options = {
            "num_ctx": 8192,      # Konteks yang sangat besar
            "num_gpu": 1,        # Gunakan 1 GPU
            "num_thread": 4,     # Gunakan 4 thread CPU
            "temperature": 0.8,   # Suhu yang lebih tinggi untuk kreativitas
            "top_p": 0.95,       # Top-p sampling yang lebih tinggi
            "top_k": 60,         # Top-k sampling yang lebih tinggi
            "repeat_penalty": 1.05 # Penalti pengulangan yang lebih rendah
        }
        print("\n🔄 Menggunakan konfigurasi QUALITY...")
    else:  # Fast (default)
        options = {
            "num_ctx": 2048,       # Konteks yang lebih kecil untuk kecepatan
            "num_gpu": 1,         # Gunakan 1 GPU
            "num_thread": 8,      # Gunakan lebih banyak thread CPU
            "temperature": 0.5,   # Suhu yang lebih rendah untuk respons lebih cepat
            "top_p": 0.7,         # Top-p sampling yang lebih rendah
            "top_k": 20,          # Top-k sampling yang lebih rendah
            "repeat_penalty": 1.1, # Penalti pengulangan
            "seed": 42            # Seed tetap untuk konsistensi
        }
        print("\n🔄 Menggunakan konfigurasi FAST...")
    
    # Inisialisasi agen dengan opsi kecepatan
    print("\n🔄 Menginisialisasi AI Agent...")
    try:
        agent = OllamaAgent(model=model_name, base_url="http://localhost:11434", options=options)
        print("✅ Inisialisasi berhasil!")
    except Exception as e:
        print(f"❌ Error saat inisialisasi agent: {str(e)}")
        return
    
    # Daftarkan beberapa tool contoh
    print("\n🔧 Mendaftarkan tools...")
    
    # Tool untuk mendapatkan waktu saat ini
    def get_time():
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Tool untuk melakukan perhitungan sederhana
    def calculate(expression):
        try:
            return eval(expression)
        except Exception as e:
            return f"Error: {str(e)}"
    
    # Daftarkan tools
    agent.register_tool("get_time", get_time, "Mendapatkan waktu saat ini")
    agent.register_tool("calculate", calculate, "Melakukan perhitungan matematika sederhana")
    
    # Set system prompt untuk agen
    system_prompt = """
    Kamu adalah asisten AI yang cerdas dan membantu. Kamu dapat menggunakan tools berikut:
    - get_time: Mendapatkan waktu saat ini
    - calculate: Melakukan perhitungan matematika sederhana
    
    Jika pengguna meminta kamu menggunakan tool, gunakan format berikut:
    ```json
    {"tool": "nama_tool", "params": {"param1": "nilai1"}}
    ```
    """
    
    agent.set_system_prompt(system_prompt)
    
    # Pilih mode
    print("\n🔄 Pilih mode interaksi:")
    print("  1. Mode normal (tanpa tools)")
    print("  2. Mode agentic (dengan tools)")
    
    mode = input("\nPilihan [1-2, default=2]: ").strip() or "2"
    
    # Mulai percakapan
    print("\n💬 Memulai percakapan. Ketik 'exit' untuk keluar.")
    print("\nKonfigurasi aktif dengan parameter:")
    for key, value in options.items():
        print(f"  - {key}: {value}")
    print("\nSiap menerima perintah!")
    
    while True:
        user_input = input("\n👤 Anda: ")
        if user_input.lower() == "exit":
            break
            
        print("\n🤖 AI: ", end="")
        
        try:
            if mode == "1":  # Mode normal
                # Gunakan streaming untuk respons real-time
                for chunk in agent.ask(user_input, stream=True):
                    print(chunk, end="", flush=True)
                print()  # Baris baru setelah selesai
            else:  # Mode agentic
                # Jalankan agen dengan tools
                response = agent.run_agent(user_input)
                print(response)
        except Exception as e:
            print(f"\n❌ Error: {str(e)}")

if __name__ == "__main__":
    main()