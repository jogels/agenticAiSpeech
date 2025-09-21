import pyttsx3
import time
import threading
import sys

print("🔊 Test Text-to-Speech dengan Alternatif...")

def test_pyttsx3_advanced():
    """Test pyttsx3 dengan konfigurasi advanced"""
    try:
        # Inisialisasi engine
        engine = pyttsx3.init()
        
        # Cek driver
        driver = engine.getProperty('driver')
        print(f"🔧 Driver: {driver}")
        
        # Set voice ke Zira (perempuan) jika ada
        voices = engine.getProperty('voices')
        for voice in voices:
            if 'zira' in voice.name.lower():
                engine.setProperty('voice', voice.id)
                print(f"👩 Menggunakan voice: {voice.name}")
                break
        
        # Konfigurasi
        engine.setProperty('rate', 150)
        engine.setProperty('volume', 1.0)
        
        # Test dengan callback
        def onStart(name):
            print(f"🗣️  Mulai: {name}")
        
        def onWord(name, location, length):
            print(f"📝 Kata: {name[location:location+length]}")
        
        def onEnd(name, completed):
            print(f"✅ Selesai: {name} (completed: {completed})")
        
        # Set callbacks
        engine.connect('started-utterance', onStart)
        engine.connect('started-word', onWord)
        engine.connect('finished-utterance', onEnd)
        
        # Text
        text = "Halo, ini adalah test suara dari Python. Apakah Anda bisa mendengar saya?"
        
        print(f"💬 Text: {text}")
        print("🗣️  Mulai berbicara...")
        
        # Ucapkan
        engine.say(text)
        engine.runAndWait()
        
        print("✅ Test selesai!")
        
    except Exception as e:
        print(f"❌ Error: {e}")

def test_windows_sapi():
    """Test menggunakan Windows SAPI langsung"""
    try:
        import win32com.client
        
        print("\n🔊 Test Windows SAPI...")
        
        # Buat objek SAPI
        speaker = win32com.client.Dispatch("SAPI.SpVoice")
        
        # Set properties
        speaker.Rate = 0  # Normal speed
        speaker.Volume = 100  # Max volume
        
        # Test
        text = "Hello from Windows SAPI. Can you hear me?"
        print(f"💬 Text: {text}")
        
        speaker.Speak(text)
        print("✅ SAPI test selesai!")
        
    except ImportError:
        print("❌ win32com tidak tersedia. Install: pip install pywin32")
    except Exception as e:
        print(f"❌ SAPI Error: {e}")

def test_simple_beep():
    """Test dengan beep sederhana"""
    try:
        import winsound
        
        print("\n🔔 Test Beep...")
        
        # Test beep dengan frekuensi berbeda
        frequencies = [440, 880, 1320]  # A4, A5, E6
        
        for freq in frequencies:
            print(f"🔊 Beep {freq}Hz...")
            winsound.Beep(freq, 500)
            time.sleep(0.5)
        
        print("✅ Beep test selesai!")
        
    except Exception as e:
        print(f"❌ Beep Error: {e}")

def main():
    print("="*60)
    print("🔊 DIAGNOSTIK AUDIO SISTEM")
    print("="*60)
    
    # Test 1: Beep sederhana
    test_simple_beep()
    
    # Test 2: Windows SAPI
    test_windows_sapi()
    
    # Test 3: pyttsx3 advanced
    test_pyttsx3_advanced()
    
    print("\n" + "="*60)
    print("📋 HASIL DIAGNOSTIK:")
    print("="*60)
    print("1. Jika beep terdengar → Audio system OK")
    print("2. Jika SAPI bekerja → Windows TTS OK")
    print("3. Jika pyttsx3 bekerja → Python TTS OK")
    print("\n💡 Jika tidak ada yang terdengar:")
    print("   - Cek volume Windows")
    print("   - Cek audio device")
    print("   - Restart aplikasi")
    print("   - Jalankan sebagai admin")

if __name__ == "__main__":
    main()
