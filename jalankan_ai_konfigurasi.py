import sys
import os

# Pastikan requests sudah terinstal
try:
    import requests
except ImportError:
    print("Menginstal modul requests...")
    os.system("pip install requests")
    import requests

# Import OllamaAgent dari file test.py dan konfigurasi
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from test import OllamaAgent
from ollama_config import get_config

def main():
    print("="*50)
    print("🚀 MENJALANKAN AI AGENT DENGAN OLLAMA (KONFIGURASI) 🚀")
    print("="*50)
    
    # Cek apakah Ollama berjalan
    try:
        response = requests.get("http://localhost:11434/api/tags")
        if response.status_code != 200:
            print("❌ Ollama tidak berjalan. Pastikan server Ollama sudah dijalankan.")
            return
    except Exception as e:
        print(f"❌ Error saat menghubungi Ollama: {str(e)}")
        print("Pastikan Ollama berjalan di http://localhost:11434")
        return
    
    # Dapatkan daftar model yang tersedia
    models = response.json().get("models", [])
    if not models:
        print("⚠️ Tidak ada model yang tersedia. Gunakan 'ollama pull mistral' untuk mengunduh model.")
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
    print("  4. Low Resource (untuk perangkat dengan spesifikasi rendah)")
    
    config_choice = input("\nPilihan [1-4, default=1]: ").strip() or "1"
    
    # Tentukan mode konfigurasi
    config_modes = {"1": "default", "2": "fast", "3": "quality", "4": "low_resource"}
    config_mode = config_modes.get(config_choice, "default")
    
    # Dapatkan konfigurasi
    config = get_config(config_mode)
    
    # Inisialisasi agen dengan konfigurasi yang dipilih
    print(f"\n🔄 Menginisialisasi AI Agent dengan mode {config_mode}...")
    agent = OllamaAgent(model=model_name, base_url="http://localhost:11434", options=config)
    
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
    for key, value in config.items():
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