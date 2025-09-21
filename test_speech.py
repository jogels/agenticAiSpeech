import pyttsx3
import time

print("🔊 Memulai Text-to-Speech...")

try:
    # Inisialisasi engine
    engine = pyttsx3.init()
    print("✅ Engine TTS berhasil diinisialisasi")
    
    # Cek driver yang tersedia
    voices = engine.getProperty('voices')
    print(f"📢 Jumlah voice tersedia: {len(voices)}")
    
    # Tampilkan daftar voice
    for i, voice in enumerate(voices):
        print(f"   {i}: {voice.name} ({voice.languages})")
    
    # Set properties
    engine.setProperty("rate", 150)  # kecepatan bicara
    engine.setProperty("volume", 0.9)  # volume (0-1)
    
    # Cek properties
    print(f"🎵 Rate: {engine.getProperty('rate')}")
    print(f"🔊 Volume: {engine.getProperty('volume')}")
    
    # Text yang akan diucapkan
    text = "Halo, saya AI yang bisa bicara langsung dari Python."
    print(f"💬 Text: {text}")
    
    # Ucapkan text
    print("🗣️  Mulai berbicara...")
    engine.say(text)
    engine.runAndWait()
    
    print("✅ Selesai berbicara!")
    
except Exception as e:
    print(f"❌ Error: {str(e)}")
    print("\n💡 Kemungkinan solusi:")
    print("1. Install driver audio: pip install pywin32")
    print("2. Cek volume sistem")
    print("3. Cek speaker/headphone terhubung")
    print("4. Jalankan sebagai administrator")
