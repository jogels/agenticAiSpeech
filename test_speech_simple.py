import pyttsx3
import time

print("🔊 Test Text-to-Speech Sederhana...")

def test_tts():
    try:
        # Inisialisasi engine
        engine = pyttsx3.init()
        
        # Cek apakah engine berhasil
        if not engine:
            print("❌ Gagal menginisialisasi engine TTS")
            return False
        
        print("✅ Engine TTS berhasil diinisialisasi")
        
        # Set properties
        engine.setProperty('rate', 150)
        engine.setProperty('volume', 1.0)
        
        # Cek voice
        voices = engine.getProperty('voices')
        if voices:
            # Pilih voice pertama
            engine.setProperty('voice', voices[0].id)
            print(f"🗣️  Voice: {voices[0].name}")
        
        # Test dengan text pendek
        text = "Hello, this is a test."
        print(f"💬 Text: {text}")
        
        # Ucapkan text
        print("🗣️  Mulai berbicara...")
        engine.say(text)
        engine.runAndWait()
        
        print("✅ Selesai!")
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_with_different_voices():
    """Test dengan voice yang berbeda"""
    try:
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        
        print(f"\n📢 Testing {len(voices)} voice...")
        
        for i, voice in enumerate(voices):
            print(f"\n🗣️  Voice {i+1}: {voice.name}")
            
            engine.setProperty('voice', voice.id)
            engine.setProperty('rate', 120)
            engine.setProperty('volume', 1.0)
            
            text = f"Hello, this is voice {i+1}"
            print(f"💬 Text: {text}")
            
            engine.say(text)
            engine.runAndWait()
            
            time.sleep(1)  # Pause antar voice
        
        print("\n✅ Semua voice test selesai!")
        
    except Exception as e:
        print(f"❌ Voice test error: {e}")

def main():
    print("="*50)
    print("🔊 TEST TEXT-TO-SPEECH")
    print("="*50)
    
    # Test 1: Basic TTS
    success = test_tts()
    
    if success:
        print("\n✅ TTS bekerja dengan baik!")
        
        # Test 2: Different voices
        test_with_different_voices()
        
        print("\n🎉 Semua test berhasil!")
        print("\n💡 Jika tidak mendengar suara:")
        print("   1. Cek volume Windows")
        print("   2. Cek audio device")
        print("   3. Restart aplikasi")
        print("   4. Jalankan sebagai administrator")
    else:
        print("\n❌ TTS tidak bekerja")
        print("\n💡 Solusi:")
        print("   1. Install: pip install pyttsx3")
        print("   2. Install: pip install pywin32")
        print("   3. Restart Python")
        print("   4. Cek audio device Windows")

if __name__ == "__main__":
    main()
