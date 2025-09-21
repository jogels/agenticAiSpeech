import pyttsx3
import time
import sys

print("🔊 Memulai Text-to-Speech (Versi Diperbaiki)...")

def test_audio_system():
    """Test sistem audio"""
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
        
        # Pilih voice Indonesia jika ada
        indonesian_voice = None
        for voice in voices:
            if 'id' in str(voice.languages).lower() or 'indonesia' in voice.name.lower():
                indonesian_voice = voice
                break
        
        if indonesian_voice:
            engine.setProperty('voice', indonesian_voice.id)
            print(f"🇮🇩 Menggunakan voice Indonesia: {indonesian_voice.name}")
        else:
            print("🇺🇸 Menggunakan voice default (English)")
        
        # Set properties
        engine.setProperty("rate", 120)  # Lebih lambat
        engine.setProperty("volume", 1.0)  # Volume maksimal
        
        # Cek properties
        print(f"🎵 Rate: {engine.getProperty('rate')}")
        print(f"🔊 Volume: {engine.getProperty('volume')}")
        print(f"🗣️  Voice: {engine.getProperty('voice')}")
        
        # Test dengan text pendek dulu
        test_texts = [
            "Hello",
            "Halo",
            "Test audio",
            "Suara bekerja"
        ]
        
        for i, text in enumerate(test_texts):
            print(f"\n💬 Test {i+1}: {text}")
            print("🗣️  Mulai berbicara...")
            
            engine.say(text)
            engine.runAndWait()
            
            print("✅ Selesai berbicara!")
            time.sleep(1)  # Pause antar test
        
        print("\n🎉 Semua test selesai!")
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        print("\n💡 Kemungkinan solusi:")
        print("1. Install driver audio: pip install pywin32")
        print("2. Cek volume sistem Windows")
        print("3. Cek speaker/headphone terhubung")
        print("4. Jalankan sebagai administrator")
        print("5. Restart aplikasi")
        print("6. Cek audio device di Windows")

def test_simple_tts():
    """Test TTS sederhana"""
    try:
        import winsound
        print("\n🔔 Test suara sistem...")
        winsound.Beep(1000, 500)  # Frekuensi 1000Hz, durasi 500ms
        print("✅ Suara sistem bekerja")
    except Exception as e:
        print(f"❌ Suara sistem tidak bekerja: {e}")

if __name__ == "__main__":
    # Test suara sistem dulu
    test_simple_tts()
    
    # Test TTS
    test_audio_system()
    
    print("\n" + "="*50)
    print("📋 Troubleshooting:")
    print("1. Pastikan volume Windows tidak muted")
    print("2. Cek audio device di Control Panel")
    print("3. Coba jalankan: pip install pywin32")
    print("4. Restart Python dan jalankan ulang")
    print("5. Jalankan sebagai administrator")
