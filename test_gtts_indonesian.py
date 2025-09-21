from gtts import gTTS
import pygame
import tempfile
import os
import time

print("🇮🇩 Test Google Text-to-Speech (gTTS) untuk Bahasa Indonesia...")

def test_gtts_indonesian():
    """Test gTTS dengan bahasa Indonesia"""
    try:
        # Inisialisasi pygame
        pygame.mixer.init()
        print("✅ Pygame berhasil diinisialisasi")
        
        # Test text bahasa Indonesia
        test_texts = [
            "Halo, selamat pagi!",
            "Saya adalah asisten AI yang menggunakan Google Text-to-Speech.",
            "Kualitas suara ini sangat bagus untuk bahasa Indonesia.",
            "Terima kasih telah menggunakan aplikasi ini.",
            "Sampai jumpa lagi!"
        ]
        
        print(f"\n📝 Test dengan {len(test_texts)} text bahasa Indonesia:")
        print("="*60)
        
        for i, text in enumerate(test_texts, 1):
            print(f"\n🗣️  Test {i}: {text}")
            print("🔊 Mengucapkan...")
            
            # Buat objek gTTS dengan bahasa Indonesia
            tts = gTTS(text=text, lang='id', slow=False)
            
            # Simpan ke file temporary
            temp_file = os.path.join(tempfile.gettempdir(), f"gtts_test_{i}.mp3")
            tts.save(temp_file)
            
            # Play audio
            pygame.mixer.music.load(temp_file)
            pygame.mixer.music.play()
            
            # Tunggu sampai selesai
            while pygame.mixer.music.get_busy():
                time.sleep(0.1)
            
            print("✅ Selesai!")
            
            # Hapus file temporary
            try:
                os.remove(temp_file)
            except:
                pass
            
            # Pause antar test
            if i < len(test_texts):
                input("⏸️  Tekan Enter untuk melanjutkan...")
        
        print("\n🎉 Semua test gTTS berhasil!")
        return True
        
    except Exception as e:
        print(f"❌ Error gTTS: {e}")
        return False

def test_gtts_languages():
    """Test gTTS dengan berbagai bahasa"""
    try:
        languages = [
            ('id', 'Bahasa Indonesia'),
            ('en', 'Bahasa Inggris'),
            ('jw', 'Bahasa Jawa'),
            ('su', 'Bahasa Sunda'),
            ('ms', 'Bahasa Melayu')
        ]
        
        test_text = "Halo, ini adalah test Google Text-to-Speech."
        
        print(f"\n🌍 Test dengan berbagai bahasa:")
        print("="*50)
        
        for lang_code, lang_name in languages:
            print(f"\n🗣️  {lang_name} ({lang_code}):")
            print(f"💬 Text: {test_text}")
            print("🔊 Mengucapkan...")
            
            try:
                # Buat objek gTTS
                tts = gTTS(text=test_text, lang=lang_code, slow=False)
                
                # Simpan ke file temporary
                temp_file = os.path.join(tempfile.gettempdir(), f"gtts_{lang_code}.mp3")
                tts.save(temp_file)
                
                # Play audio
                pygame.mixer.music.load(temp_file)
                pygame.mixer.music.play()
                
                # Tunggu sampai selesai
                while pygame.mixer.music.get_busy():
                    time.sleep(0.1)
                
                print("✅ Selesai!")
                
                # Hapus file temporary
                try:
                    os.remove(temp_file)
                except:
                    pass
                
                # Pause antar bahasa
                input("⏸️  Tekan Enter untuk melanjutkan...")
                
            except Exception as e:
                print(f"❌ Error dengan {lang_name}: {e}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error test bahasa: {e}")
        return False

def test_gtts_quality():
    """Test kualitas gTTS dengan text panjang"""
    try:
        long_text = """
        Selamat datang di aplikasi Google Text-to-Speech untuk bahasa Indonesia. 
        Aplikasi ini menggunakan teknologi Google yang sangat canggih untuk menghasilkan 
        suara yang natural dan mudah dipahami. Kualitas suara yang dihasilkan sangat 
        bagus dan cocok untuk berbagai keperluan seperti asisten virtual, 
        aplikasi pembelajaran, dan banyak lagi.
        """
        
        print(f"\n📖 Test kualitas dengan text panjang:")
        print("="*50)
        print(f"💬 Text: {long_text[:100]}...")
        print("🔊 Mengucapkan...")
        
        # Buat objek gTTS
        tts = gTTS(text=long_text, lang='id', slow=False)
        
        # Simpan ke file temporary
        temp_file = os.path.join(tempfile.gettempdir(), "gtts_quality_test.mp3")
        tts.save(temp_file)
        
        # Play audio
        pygame.mixer.music.load(temp_file)
        pygame.mixer.music.play()
        
        # Tunggu sampai selesai
        while pygame.mixer.music.get_busy():
            time.sleep(0.1)
        
        print("✅ Test kualitas selesai!")
        
        # Hapus file temporary
        try:
            os.remove(temp_file)
        except:
            pass
        
        return True
        
    except Exception as e:
        print(f"❌ Error test kualitas: {e}")
        return False

def main():
    print("="*60)
    print("🇮🇩 TEST GOOGLE TEXT-TO-SPEECH (gTTS)")
    print("="*60)
    
    # Test 1: Bahasa Indonesia
    print("\n1️⃣  Testing gTTS Bahasa Indonesia...")
    success1 = test_gtts_indonesian()
    
    # Test 2: Berbagai bahasa
    print("\n2️⃣  Testing gTTS Berbagai Bahasa...")
    success2 = test_gtts_languages()
    
    # Test 3: Kualitas
    print("\n3️⃣  Testing Kualitas gTTS...")
    success3 = test_gtts_quality()
    
    print("\n" + "="*60)
    print("📋 HASIL TEST:")
    print("="*60)
    print(f"Bahasa Indonesia: {'✅ Berhasil' if success1 else '❌ Gagal'}")
    print(f"Berbagai Bahasa: {'✅ Berhasil' if success2 else '❌ Gagal'}")
    print(f"Kualitas: {'✅ Berhasil' if success3 else '❌ Gagal'}")
    
    if success1 or success2 or success3:
        print("\n🎉 gTTS berfungsi dengan baik!")
        print("💡 Rekomendasi:")
        print("   - gTTS memberikan kualitas suara terbaik untuk bahasa Indonesia")
        print("   - Suara natural dan mudah dipahami")
        print("   - Mendukung banyak bahasa")
        print("   - Cocok untuk aplikasi AI")
    else:
        print("\n❌ gTTS tidak berfungsi")
        print("💡 Solusi:")
        print("   1. Cek koneksi internet")
        print("   2. Install: pip install gTTS pygame")
        print("   3. Restart aplikasi")

if __name__ == "__main__":
    main()
