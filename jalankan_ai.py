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
from test import OllamaAgent

def main():
    print("="*50)
    print("🤖 MENJALANKAN AI AGENT DENGAN OLLAMA 🤖")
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
    
    # Inisialisasi agen
    print("\n🔄 Menginisialisasi AI Agent...")
    agent = OllamaAgent(model=model_name, base_url="http://localhost:11434")
    
    # Mengatur system prompt
    agent.set_system_prompt("""
    Kamu adalah asisten AI yang membantu pengguna dengan berbagai tugas.
    Kamu dapat menggunakan tools yang tersedia untuk menyelesaikan tugas.
    Jika kamu perlu menggunakan tool, gunakan format berikut:
    {"tool": "nama_tool", "params": {"param1": "nilai1", "param2": "nilai2"}}
    """)
    
    # Mendaftarkan beberapa tool contoh
    import time
    
    def get_current_time():
        return time.strftime("%Y-%m-%d %H:%M:%S")
    
    def calculate(expression):
        try:
            return eval(expression)
        except Exception as e:
            return f"Error: {str(e)}"
    
    # Mendaftarkan tools
    agent.register_tool(
        "get_time",
        get_current_time,
        "Mendapatkan waktu saat ini dalam format YYYY-MM-DD HH:MM:SS"
    )
    
    agent.register_tool(
        "calculate",
        calculate,
        "Menghitung ekspresi matematika. Contoh: 2 + 2, 3 * 5, dll."
    )
    
    print("✅ AI Agent siap digunakan!")
    print("\n" + "-"*50)
    print("💬 MULAI PERCAKAPAN")
    print("-"*50)
    
    # Loop percakapan
    try:
        while True:
            # Dapatkan input dari pengguna
            user_input = input("\n🧑 Anda: ")
            if user_input.lower() in ["exit", "quit", "keluar"]:
                print("\n👋 Terima kasih telah menggunakan AI Agent!")
                break
            
            # Mode agentic atau biasa
            use_agent = "tool" in user_input.lower() or "alat" in user_input.lower() or "hitung" in user_input.lower() or "waktu" in user_input.lower()
            
            print("\n🤖 AI: ", end="")
            
            # Jalankan agen atau tanya jawab biasa
            if use_agent:
                response = agent.run_agent(user_input)
                print(response)
            else:
                # Gunakan streaming untuk respons real-time
                for chunk in agent.ask(user_input, stream=True):
                    print(chunk, end="", flush=True)
                print()
    
    except KeyboardInterrupt:
        print("\n\n👋 Terima kasih telah menggunakan AI Agent!")
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")

if __name__ == "__main__":
    main()