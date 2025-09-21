import subprocess
import sys
import os

print("🇮🇩 Install Voice Bahasa Indonesia untuk Windows...")

def check_voice_packs():
    """Cek voice pack yang tersedia di Windows"""
    try:
        # Cek voice yang sudah terinstall
        result = subprocess.run(['powershell', '-Command', 
                               'Get-WmiObject -Class Win32_SystemDriver | Where-Object {$_.Name -like "*SAPI*"} | Select-Object Name, State'],
                               capture_output=True, text=True)
        
        print("🔍 Voice packs yang terinstall:")
        print(result.stdout)
        
        return True
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def install_indonesian_voice():
    """Instruksi untuk install voice bahasa Indonesia"""
    print("\n📋 CARA INSTALL VOICE BAHASA INDONESIA:")
    print("="*50)
    
    print("\n1️⃣  Melalui Windows Settings:")
    print("   - Buka Settings > Time & Language > Language")
    print("   - Klik 'Add a language'")
    print("   - Cari 'Indonesian' atau 'Bahasa Indonesia'")
    print("   - Install language pack")
    print("   - Setelah install, buka Speech settings")
    print("   - Pilih voice Indonesia")
    
    print("\n2️⃣  Melalui Control Panel:")
    print("   - Buka Control Panel > Speech Recognition")
    print("   - Klik 'Text to Speech'")
    print("   - Tab 'Voice Selection'")
    print("   - Pilih voice Indonesia jika tersedia")
    
    print("\n3️⃣  Download Voice Pack (Manual):")
    print("   - Kunjungi: https://www.microsoft.com/en-us/download/details.aspx?id=27224")
    print("   - Download 'Microsoft Speech Platform - Runtime Languages'")
    print("   - Install voice pack bahasa Indonesia")
    
    print("\n4️⃣  Alternatif - Gunakan Online TTS:")
    print("   - Google Translate TTS")
    print("   - Microsoft Edge Read Aloud")
    print("   - Browser dengan TTS Indonesia")

def test_current_voices():
    """Test voice yang tersedia saat ini"""
    try:
        import pyttsx3
        
        print("\n🔊 Testing Voice Saat Ini...")
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        
        print(f"\n📢 Voice Tersedia ({len(voices)} voice):")
        for i, voice in enumerate(voices):
            print(f"   {i+1}. {voice.name}")
            print(f"      Languages: {voice.languages}")
        
        # Test dengan text Indonesia
        test_text = "Halo, ini adalah test voice untuk bahasa Indonesia."
        print(f"\n💬 Test Text: {test_text}")
        
        for i, voice in enumerate(voices):
            print(f"\n🗣️  Testing Voice {i+1}: {voice.name}")
            engine.setProperty('voice', voice.id)
            engine.setProperty('rate', 120)
            engine.setProperty('volume', 0.9)
            
            engine.say(test_text)
            engine.runAndWait()
            
            if i < len(voices) - 1:
                continue_test = input("Lanjut ke voice berikutnya? (y/n): ").strip().lower()
                if continue_test == 'n':
                    break
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing voices: {e}")
        return False

def create_voice_installer():
    """Buat script installer voice"""
    installer_script = '''@echo off
echo Installing Indonesian Voice Pack for Windows...

echo.
echo Step 1: Checking Windows version...
ver

echo.
echo Step 2: Opening Language Settings...
start ms-settings:regionlanguage

echo.
echo Step 3: Instructions:
echo 1. Click "Add a language"
echo 2. Search for "Indonesian" or "Bahasa Indonesia"
echo 3. Install the language pack
echo 4. Go to Speech settings
echo 5. Select Indonesian voice

echo.
echo Step 4: Opening Speech Settings...
start ms-settings:speech

echo.
echo Installation instructions completed!
echo Please follow the steps above to install Indonesian voice.
pause
'''
    
    with open("install_indonesian_voice.bat", "w", encoding="utf-8") as f:
        f.write(installer_script)
    
    print("✅ Script installer dibuat: install_indonesian_voice.bat")
    print("💡 Jalankan file .bat untuk membuka pengaturan Windows")

def main():
    print("="*60)
    print("🇮🇩 INSTALL VOICE BAHASA INDONESIA")
    print("="*60)
    
    # Cek voice packs
    print("\n1️⃣  Checking current voice packs...")
    check_voice_packs()
    
    # Test voice saat ini
    print("\n2️⃣  Testing current voices...")
    test_current_voices()
    
    # Instruksi install
    print("\n3️⃣  Installation instructions...")
    install_indonesian_voice()
    
    # Buat installer script
    print("\n4️⃣  Creating installer script...")
    create_voice_installer()
    
    print("\n" + "="*60)
    print("📋 RINGKASAN:")
    print("="*60)
    print("✅ Script installer dibuat: install_indonesian_voice.bat")
    print("💡 Jalankan file .bat untuk membuka pengaturan Windows")
    print("🔊 Setelah install, restart aplikasi untuk menggunakan voice baru")
    print("📖 Baca instruksi di atas untuk install voice Indonesia")

if __name__ == "__main__":
    main()
