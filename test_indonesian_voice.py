import pyttsx3
import time

print("🇮🇩 Test Voice Bahasa Indonesia...")

def test_indonesian_voice():
    try:
        # Inisialisasi engine
        engine = pyttsx3.init()
        
        if not engine:
            print("❌ Gagal menginisialisasi engine TTS")
            return False
        
        print("✅ Engine TTS berhasil diinisialisasi")
        
        # Tampilkan semua voice tersedia
        voices = engine.getProperty('voices')
        print(f"\n📢 Daftar Voice Tersedia ({len(voices)} voice):")
        
        for i, voice in enumerate(voices):
            print(f"   {i+1}. {voice.name}")
            print(f"      Languages: {voice.languages}")
            print(f"      ID: {voice.id}")
            print()
        
        # Test dengan text bahasa Indonesia
        test_texts = [
            "Halo, selamat pagi!",
            "Saya adalah asisten AI yang bisa berbicara bahasa Indonesia.",
            "Bagaimana kabar Anda hari ini?",
            "Terima kasih telah menggunakan aplikasi ini.",
            "Sampai jumpa lagi!"
        ]
        
        # Test setiap voice
        for i, voice in enumerate(voices):
            print(f"\n🗣️  Testing Voice {i+1}: {voice.name}")
            print("="*50)
            
            # Set voice
            engine.setProperty('voice', voice.id)
            engine.setProperty('rate', 120)  # Lebih lambat untuk bahasa Indonesia
            engine.setProperty('volume', 0.9)
            
            # Test dengan text pertama
            test_text = test_texts[0]
            print(f"💬 Text: {test_text}")
            print("🔊 Mulai berbicara...")
            
            engine.say(test_text)
            engine.runAndWait()
            
            print("✅ Selesai!")
            
            # Tanya user apakah ingin lanjut
            if i < len(voices) - 1:
                continue_test = input("\n⏭️  Lanjut ke voice berikutnya? (y/n, default: y): ").strip().lower()
                if continue_test == 'n':
                    break
                print()
        
        print("\n🎉 Test selesai!")
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_windows_sapi():
    """Test Windows SAPI untuk voice Indonesia"""
    try:
        import win32com.client
        
        print("\n🔊 Test Windows SAPI...")
        
        # Buat objek SAPI
        speaker = win32com.client.Dispatch("SAPI.SpVoice")
        
        # Tampilkan voice tersedia
        voices = speaker.GetVoices()
        print(f"\n📢 Daftar Voice SAPI ({voices.Count} voice):")
        
        for i in range(voices.Count):
            voice = voices.Item(i)
            voice_name = voice.GetDescription()
            print(f"   {i+1}. {voice_name}")
        
        # Set properties
        speaker.Rate = 0  # Normal speed
        speaker.Volume = 100  # Max volume
        
        # Test dengan text bahasa Indonesia
        test_text = "Halo, ini adalah test Windows SAPI untuk bahasa Indonesia."
        print(f"\n💬 Text: {test_text}")
        print("🔊 Mulai berbicara...")
        
        speaker.Speak(test_text)
        print("✅ SAPI test selesai!")
        
        return True
        
    except ImportError:
        print("❌ win32com tidak tersedia. Install: pip install pywin32")
        return False
    except Exception as e:
        print(f"❌ SAPI Error: {e}")
        return False

def main():
    print("="*60)
    print("🇮🇩 TEST VOICE BAHASA INDONESIA")
    print("="*60)
    
    # Test 1: pyttsx3
    print("\n1️⃣  Testing pyttsx3...")
    success1 = test_indonesian_voice()
    
    # Test 2: Windows SAPI
    print("\n2️⃣  Testing Windows SAPI...")
    success2 = test_windows_sapi()
    
    print("\n" + "="*60)
    print("📋 HASIL TEST:")
    print("="*60)
    print(f"pyttsx3: {'✅ Berhasil' if success1 else '❌ Gagal'}")
    print(f"Windows SAPI: {'✅ Berhasil' if success2 else '❌ Gagal'}")
    
    if success1 or success2:
        print("\n💡 Rekomendasi:")
        if success2:
            print("   - Windows SAPI biasanya lebih baik untuk bahasa Indonesia")
        if success1:
            print("   - pyttsx3 sebagai alternatif")
        print("   - Pilih voice yang terdengar paling natural")
    else:
        print("\n❌ Tidak ada TTS yang bekerja")
        print("💡 Solusi:")
        print("   1. Install: pip install pyttsx3")
        print("   2. Install: pip install pywin32")
        print("   3. Cek audio device Windows")
        print("   4. Restart aplikasi")

if __name__ == "__main__":
    main()
