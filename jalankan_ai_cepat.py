import sys
import os
import json
import time

# Pastikan requests sudah terinstal
try:
    import requests
except ImportError:
    print("Menginstal modul requests...")
    os.system("pip install requests")
    import requests

# Pastikan gTTS sudah terinstal untuk text-to-speech (prioritas utama)
try:
    from gtts import gTTS
    import pygame
    import tempfile
    import os
    GTTS_AVAILABLE = True
    print("✅ gTTS (Google Text-to-Speech) tersedia - Kualitas terbaik untuk bahasa Indonesia")
except ImportError:
    print("Menginstal gTTS dan pygame untuk text-to-speech...")
    os.system("pip install gTTS pygame")
    try:
        from gtts import gTTS
        import pygame
        import tempfile
        GTTS_AVAILABLE = True
        print("✅ gTTS berhasil diinstal")
    except ImportError:
        print("⚠️  gTTS tidak dapat diinstal. Mencoba alternatif...")
        GTTS_AVAILABLE = False

# Fallback ke pyttsx3 jika gTTS tidak tersedia
try:
    import pyttsx3
    PYTTSX3_AVAILABLE = True
except ImportError:
    print("Menginstal pyttsx3 sebagai fallback...")
    os.system("pip install pyttsx3")
    try:
        import pyttsx3
        PYTTSX3_AVAILABLE = True
    except ImportError:
        print("⚠️  pyttsx3 tidak dapat diinstal.")
        PYTTSX3_AVAILABLE = False

# Coba install library tambahan untuk voice Indonesia yang lebih baik
try:
    import win32com.client
    WINDOWS_SAPI_AVAILABLE = True
except ImportError:
    print("Menginstal pywin32 untuk Windows SAPI...")
    os.system("pip install pywin32")
    try:
        import win32com.client
        WINDOWS_SAPI_AVAILABLE = True
    except ImportError:
        WINDOWS_SAPI_AVAILABLE = False

# Import OllamaAgent dari file test.py
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from test import OllamaAgent

# Text-to-Speech functionality dengan gTTS (Google Text-to-Speech)
class TextToSpeech:
    def __init__(self):
        self.enabled = False
        self.use_gtts = False
        self.engine = None
        self.sapi_engine = None
        self.temp_dir = tempfile.gettempdir()
        
        # Prioritas 1: gTTS (Google Text-to-Speech) - Terbaik untuk bahasa Indonesia
        if GTTS_AVAILABLE:
            try:
                # Inisialisasi pygame untuk audio playback
                pygame.mixer.init()
                self.use_gtts = True
                self.enabled = True
                print("🇮🇩 Text-to-Speech (gTTS) - Kualitas terbaik untuk bahasa Indonesia")
                print("✅ Google Text-to-Speech berhasil diinisialisasi")
                return
            except Exception as e:
                print(f"⚠️  gTTS tidak dapat diinisialisasi: {e}")
        
        # Prioritas 2: Windows SAPI
        if WINDOWS_SAPI_AVAILABLE:
            try:
                self.sapi_engine = win32com.client.Dispatch("SAPI.SpVoice")
                if self.sapi_engine:
                    # Konfigurasi SAPI
                    self.sapi_engine.Rate = 0  # Normal speed
                    self.sapi_engine.Volume = 100  # Max volume
                    
                    # Cari voice Indonesia di SAPI
                    voices = self.sapi_engine.GetVoices()
                    indonesian_voice = None
                    
                    print("🔍 Mencari voice bahasa Indonesia...")
                    for i in range(voices.Count):
                        voice = voices.Item(i)
                        voice_name = voice.GetDescription()
                        print(f"   - {voice_name}")
                        
                        # Cari voice Indonesia
                        if any(keyword in voice_name.lower() for keyword in ['indonesia', 'indonesian', 'id-id', 'id_ID']):
                            indonesian_voice = voice
                            break
                    
                    if indonesian_voice:
                        self.sapi_engine.Voice = indonesian_voice
                        print(f"🇮🇩 TTS Voice (SAPI): {indonesian_voice.GetDescription()}")
                    else:
                        print("🇺🇸 TTS Voice (SAPI): Default English")
                    
                    self.enabled = True
                    print("✅ Text-to-Speech (Windows SAPI) berhasil diinisialisasi")
                    return
            except Exception as e:
                print(f"⚠️  Windows SAPI tidak tersedia: {e}")
        
        # Prioritas 3: pyttsx3 (fallback)
        if PYTTSX3_AVAILABLE:
            try:
                self.engine = pyttsx3.init()
                if self.engine:
                    # Konfigurasi TTS
                    self.engine.setProperty('rate', 120)  # Lebih lambat untuk bahasa Indonesia
                    self.engine.setProperty('volume', 0.9)  # Volume (0-1)
                    
                    # Pilih voice terbaik
                    voices = self.engine.getProperty('voices')
                    if voices:
                        # Cari voice Indonesia atau voice perempuan
                        indonesian_voice = None
                        female_voice = None
                        
                        print("🔍 Mencari voice terbaik...")
                        for voice in voices:
                            voice_name = voice.name
                            print(f"   - {voice_name}")
                            
                            # Cari voice Indonesia
                            if any(keyword in voice_name.lower() for keyword in ['indonesia', 'indonesian', 'id-id', 'id_ID']):
                                indonesian_voice = voice
                                break
                            # Cari voice perempuan (biasanya lebih natural)
                            elif any(keyword in voice_name.lower() for keyword in ['zira', 'female', 'woman', 'girl']):
                                female_voice = voice
                        
                        if indonesian_voice:
                            self.engine.setProperty('voice', indonesian_voice.id)
                            print(f"🇮🇩 TTS Voice: {indonesian_voice.name}")
                        elif female_voice:
                            self.engine.setProperty('voice', female_voice.id)
                            print(f"👩 TTS Voice: {female_voice.name}")
                        else:
                            self.engine.setProperty('voice', voices[0].id)
                            print(f"🗣️  TTS Voice: {voices[0].name}")
                    
                    self.enabled = True
                    print("✅ Text-to-Speech (pyttsx3) berhasil diinisialisasi")
                else:
                    print("❌ Gagal menginisialisasi TTS engine")
            except Exception as e:
                print(f"❌ Error menginisialisasi TTS: {e}")
                self.enabled = False
        else:
            print("⚠️  Text-to-Speech tidak tersedia")
    
    def speak(self, text):
        """Mengucapkan text jika TTS tersedia dan enabled"""
        if self.enabled and text.strip():
            try:
                print(f"🔊 Mengucapkan: {text[:50]}{'...' if len(text) > 50 else ''}")
                
                if self.use_gtts:
                    # Gunakan gTTS (Google Text-to-Speech)
                    self._speak_gtts(text)
                elif self.sapi_engine:
                    # Gunakan Windows SAPI
                    self.sapi_engine.Speak(text)
                elif self.engine:
                    # Gunakan pyttsx3
                    self.engine.say(text)
                    self.engine.runAndWait()
                    
            except Exception as e:
                print(f"❌ Error TTS: {e}")
    
    def _speak_gtts(self, text):
        """Mengucapkan text menggunakan gTTS"""
        try:
            # Buat objek gTTS dengan bahasa Indonesia
            tts = gTTS(text=text, lang='id', slow=False)
            
            # Simpan ke file temporary
            temp_file = os.path.join(self.temp_dir, f"tts_{int(time.time())}.mp3")
            tts.save(temp_file)
            
            # Play audio menggunakan pygame
            pygame.mixer.music.load(temp_file)
            pygame.mixer.music.play()
            
            # Tunggu sampai selesai
            while pygame.mixer.music.get_busy():
                time.sleep(0.1)
            
            # Hapus file temporary
            try:
                os.remove(temp_file)
            except:
                pass
                
        except Exception as e:
            print(f"❌ Error gTTS: {e}")
    
    def set_enabled(self, enabled):
        """Enable/disable TTS"""
        self.enabled = enabled and (GTTS_AVAILABLE or PYTTSX3_AVAILABLE or WINDOWS_SAPI_AVAILABLE)
        if self.enabled:
            if self.use_gtts:
                print("✅ Text-to-Speech (gTTS) diaktifkan - Kualitas terbaik untuk bahasa Indonesia")
            else:
                print("✅ Text-to-Speech diaktifkan")
        else:
            print("❌ Text-to-Speech dinonaktifkan")
    
    def list_voices(self):
        """Tampilkan daftar voice yang tersedia"""
        print("\n📢 Daftar Voice Tersedia:")
        
        if self.use_gtts:
            print("   🇮🇩 Google Text-to-Speech (gTTS)")
            print("      - Bahasa Indonesia (id) - Kualitas terbaik")
            print("      - Bahasa Inggris (en) - Kualitas tinggi")
            print("      - Bahasa Jawa (jw) - Kualitas tinggi")
            print("      - Bahasa Sunda (su) - Kualitas tinggi")
            print("      - Dan banyak bahasa lainnya...")
        
        if self.sapi_engine:
            try:
                voices = self.sapi_engine.GetVoices()
                print(f"\n   🗣️  Windows SAPI ({voices.Count} voice):")
                for i in range(voices.Count):
                    voice = voices.Item(i)
                    print(f"      {i+1}. {voice.GetDescription()}")
            except Exception as e:
                print(f"❌ Error menampilkan voice SAPI: {e}")
        
        if self.engine:
            try:
                voices = self.engine.getProperty('voices')
                print(f"\n   🗣️  pyttsx3 ({len(voices)} voice):")
                for i, voice in enumerate(voices):
                    print(f"      {i+1}. {voice.name} ({voice.languages})")
            except Exception as e:
                print(f"❌ Error menampilkan voice pyttsx3: {e}")

# Import konfigurasi API keys
try:
    from config import HUGGINGFACE_API_KEY, OPENAI_API_KEY, GROQ_API_KEY, DEFAULT_MODELS, AVAILABLE_MODELS
    print("✅ File konfigurasi berhasil dimuat")
except ImportError:
    print("⚠️  File config.py tidak ditemukan. Membuat file konfigurasi...")
    # Buat file config.py jika belum ada
    config_content = '''# File konfigurasi untuk API keys
# JANGAN commit file ini ke repository public!

# Hugging Face API Configuration
HUGGINGFACE_API_KEY = "your_huggingface_token_here"

# OpenAI API Configuration (opsional)
OPENAI_API_KEY = "your_openai_api_key_here"

# Groq API Configuration (opsional)
GROQ_API_KEY = "your_groq_api_key_here"

# Default model untuk setiap provider
DEFAULT_MODELS = {
    "huggingface": "microsoft/DialoGPT-medium",
    "openai": "gpt-3.5-turbo",
    "groq": "llama3-8b-8192"
}

# Model yang tersedia untuk setiap provider
AVAILABLE_MODELS = {
    "huggingface": [
        "microsoft/DialoGPT-medium",
        "microsoft/DialoGPT-large", 
        "facebook/blenderbot-400M-distill",
        "facebook/blenderbot-1B-distill",
        "microsoft/DialoGPT-small"
    ],
    "openai": [
        "gpt-3.5-turbo",
        "gpt-4",
        "gpt-4-turbo"
    ],
    "groq": [
        "llama3-8b-8192",
        "mixtral-8x7b-32768",
        "gemma2-9b-it"
    ]
}
'''
    with open("config.py", "w", encoding="utf-8") as f:
        f.write(config_content)
    print("✅ File config.py telah dibuat. Silakan edit file tersebut untuk menambahkan API keys Anda.")
    print("💡 Baca file config.py untuk instruksi lebih lanjut.")
    sys.exit(1)

# Implementasi untuk server online dengan API key
class OnlineAIAgent:
    def __init__(self, model, base_url, api_key, provider, options=None):
        self.model = model
        self.base_url = base_url
        self.api_key = api_key
        self.provider = provider
        self.options = options or {}
        self.tools = {}
        
    def register_tool(self, name, func, description):
        self.tools[name] = {"func": func, "description": description}
        
    def set_system_prompt(self, prompt):
        self.system_prompt = prompt
        
    def ask(self, question, stream=False):
        """Mengirim pertanyaan ke server online"""
        if self.provider == "openai":
            return self._ask_openai(question, stream)
        elif self.provider == "groq":
            return self._ask_groq(question, stream)
        elif self.provider == "huggingface":
            return self._ask_huggingface(question, stream)
        else:
            return f"Error: Provider {self.provider} tidak didukung"
    
    def _ask_openai(self, question, stream=False):
        """Mengirim ke OpenAI API"""
        url = f"{self.base_url}/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        data = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": self.system_prompt or "Kamu adalah asisten AI yang membantu."},
                {"role": "user", "content": question}
            ],
            "stream": stream,
            **self.options
        }
        
        try:
            response = requests.post(url, json=data, headers=headers, stream=stream, timeout=60)
            response.raise_for_status()
            
            if stream:
                for line in response.iter_lines():
                    if line:
                        try:
                            chunk = line.decode('utf-8')
                            if chunk.startswith('data: '):
                                chunk_data = chunk[6:]
                                if chunk_data.strip() == '[DONE]':
                                    break
                                try:
                                    json_data = json.loads(chunk_data)
                                    if 'choices' in json_data and len(json_data['choices']) > 0:
                                        delta = json_data['choices'][0].get('delta', {})
                                        content = delta.get('content', '')
                                        if content:
                                            yield content
                                except json.JSONDecodeError:
                                    continue
                        except Exception:
                            continue
            else:
                result = response.json()
                return result['choices'][0]['message']['content']
                
        except Exception as e:
            return f"Error: {str(e)}"
    
    def _ask_groq(self, question, stream=False):
        """Mengirim ke Groq API"""
        url = f"{self.base_url}/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        data = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": self.system_prompt or "Kamu adalah asisten AI yang membantu."},
                {"role": "user", "content": question}
            ],
            "stream": stream,
            **self.options
        }
        
        try:
            response = requests.post(url, json=data, headers=headers, stream=stream, timeout=60)
            response.raise_for_status()
            
            if stream:
                for line in response.iter_lines():
                    if line:
                        try:
                            chunk = line.decode('utf-8')
                            if chunk.startswith('data: '):
                                chunk_data = chunk[6:]
                                if chunk_data.strip() == '[DONE]':
                                    break
                                try:
                                    json_data = json.loads(chunk_data)
                                    if 'choices' in json_data and len(json_data['choices']) > 0:
                                        delta = json_data['choices'][0].get('delta', {})
                                        content = delta.get('content', '')
                                        if content:
                                            yield content
                                except json.JSONDecodeError:
                                    continue
                        except Exception:
                            continue
            else:
                result = response.json()
                return result['choices'][0]['message']['content']
                
        except Exception as e:
            return f"Error: {str(e)}"
    
    def _ask_huggingface(self, question, stream=False):
        """Mengirim ke Hugging Face API"""
        url = f"{self.base_url}/models/{self.model}"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        # Format khusus berdasarkan model
        if "zephyr" in self.model.lower():
            # Zephyr menggunakan format chat
            messages = [
                {"role": "system", "content": self.system_prompt or "Kamu adalah asisten AI yang membantu."},
                {"role": "user", "content": question}
            ]
            
            # Convert messages to text format for Zephyr
            prompt = ""
            for msg in messages:
                if msg["role"] == "system":
                    prompt += f"<|system|>\n{msg['content']}</s>\n"
                elif msg["role"] == "user":
                    prompt += f"<|user|>\n{msg['content']}</s>\n"
                elif msg["role"] == "assistant":
                    prompt += f"<|assistant|>\n{msg['content']}</s>\n"
            
            prompt += "<|assistant|>\n"
            
            data = {
                "inputs": prompt,
                "parameters": {
                    "max_new_tokens": 200,
                    "temperature": 0.7,
                    "top_p": 0.9,
                    "do_sample": True,
                    "repetition_penalty": 1.1,
                    "stop": ["</s>", "<|user|>", "<|system|>"]
                }
            }
        elif "blenderbot" in self.model.lower():
            # BlenderBot menggunakan format khusus
            prompt = f"Human: {question}\nBot:"
            
            data = {
                "inputs": prompt,
                "parameters": {
                    "max_length": 150,
                    "temperature": 0.7,
                    "do_sample": True,
                    "top_p": 0.9,
                    "repetition_penalty": 1.1,
                    "pad_token_id": 1  # BlenderBot specific
                }
            }
        elif "gpt2" in self.model.lower():
            # GPT-2 menggunakan format sederhana
            prompt = f"Human: {question}\nAI:"
            
            data = {
                "inputs": prompt,
                "parameters": {
                    "max_length": 100,
                    "temperature": 0.7,
                    "do_sample": True,
                    "top_p": 0.9,
                    "repetition_penalty": 1.1,
                    "pad_token_id": 50256  # GPT-2 specific
                }
            }
        else:
            # Format untuk model lain (DialoGPT, dll)
            prompts_to_try = [
                f"User: {question}\nBot:",
                f"Human: {question}\nAssistant:",
                f"Q: {question}\nA:",
                question
            ]
            
            # Gunakan prompt pertama untuk model non-Zephyr
            prompt = prompts_to_try[0]
            
            data = {
                "inputs": prompt,
                "parameters": {
                    "max_length": 200,
                    "temperature": 0.7,
                    "do_sample": True,
                    "top_p": 0.9,
                    "repetition_penalty": 1.1
                }
            }
        
        try:
            response = requests.post(url, json=data, headers=headers, timeout=60)
            
            if response.status_code == 404:
                return "Model tidak ditemukan. Pastikan nama model benar."
            elif response.status_code == 503:
                return "Model sedang loading, silakan coba lagi dalam beberapa menit."
            elif response.status_code == 429:
                return "Rate limit tercapai, silakan tunggu sebentar."
            elif response.status_code == 401:
                return "API key tidak valid atau tidak memiliki akses ke model ini."
            
            response.raise_for_status()
            result = response.json()
            
            # Handle different response formats
            if isinstance(result, list) and len(result) > 0:
                generated_text = result[0].get('generated_text', '')
                
                # Clean up the response based on model type
                if "zephyr" in self.model.lower():
                    # Zephyr response cleaning
                    if '<|assistant|>' in generated_text:
                        response_text = generated_text.split('<|assistant|>')[-1].strip()
                        # Remove any remaining tags
                        response_text = response_text.replace('</s>', '').strip()
                        return response_text
                    else:
                        return generated_text.strip()
                elif "blenderbot" in self.model.lower():
                    # BlenderBot response cleaning
                    if 'Bot:' in generated_text:
                        bot_response = generated_text.split('Bot:')[-1].strip()
                        # Remove any remaining Human: or other prefixes
                        bot_response = bot_response.split('Human:')[0].strip()
                        return bot_response
                    else:
                        return generated_text.replace(prompt, '').strip()
                elif "gpt2" in self.model.lower():
                    # GPT-2 response cleaning
                    if 'AI:' in generated_text:
                        ai_response = generated_text.split('AI:')[-1].strip()
                        # Remove any remaining Human: or other prefixes
                        ai_response = ai_response.split('Human:')[0].strip()
                        return ai_response
                    else:
                        return generated_text.replace(prompt, '').strip()
                else:
                    # Other models response cleaning
                    if 'Bot:' in generated_text:
                        bot_response = generated_text.split('Bot:')[-1].strip()
                        return bot_response
                    elif 'Assistant:' in generated_text:
                        assistant_response = generated_text.split('Assistant:')[-1].strip()
                        return assistant_response
                    elif 'A:' in generated_text:
                        answer = generated_text.split('A:')[-1].strip()
                        return answer
                    else:
                        return generated_text.replace(prompt, '').strip()
                        
            elif isinstance(result, dict):
                if 'error' in result:
                    return f"Error: {result['error']}"
                else:
                    return str(result)
            else:
                return str(result)
                
        except requests.exceptions.RequestException as e:
            return f"Network Error: {str(e)}"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def run_agent(self, question):
        """Menjalankan agen dengan tools"""
        response = self.ask(question, stream=False)
        return response

def main():
    print("="*50)
    print("🚀 MENJALANKAN AI AGENT DENGAN OLLAMA (VERSI CEPAT) 🚀")
    print("="*50)
    
    # Inisialisasi Text-to-Speech
    print("\n🔊 Menginisialisasi Text-to-Speech...")
    tts = TextToSpeech()
    
    # Pilih server AI
    print("\n🌐 Pilih server AI:")
    print("  1. Server Lokal (localhost:11434) - Stable & Offline")
    print("  2. Groq API - GRATIS & SANGAT CEPAT (Recommended)")
    print("  3. OpenAI API - Berbayar tapi Powerful")
    print("  4. Hugging Face API - Gratis (Experimental)")
    
    server_choice = input("Pilih server (1/2/3/4, default: 1): ").strip() or "1"
    
    if server_choice == "1":
        # Server lokal
        base_url = "http://localhost:11434"
        api_url = "http://localhost:11434"
        print("🏠 Menggunakan server Ollama lokal...")
    elif server_choice == "2":
        # Groq API
        base_url = "https://api.groq.com/openai/v1"
        api_url = "https://api.groq.com/openai/v1"
        print("🌐 Menggunakan Groq API (GRATIS & SANGAT CEPAT)...")
        print("💡 Cara mendapatkan API Key:")
        print("   1. Kunjungi: https://console.groq.com/keys")
        print("   2. Login dengan akun Google/GitHub")
        print("   3. Klik 'Create API Key'")
        print("   4. Copy API key dan simpan dengan aman")
        print("   📖 Baca PANDUAN_GROQ_API.md untuk detail lengkap")
    elif server_choice == "3":
        # OpenAI API
        base_url = "https://api.openai.com/v1"
        api_url = "https://api.openai.com/v1"
        print("🌐 Menggunakan OpenAI API (Berbayar)...")
        print("💡 Cara mendapatkan API Key:")
        print("   1. Kunjungi: https://platform.openai.com/api-keys")
        print("   2. Login dengan akun OpenAI")
        print("   3. Klik 'Create new secret key'")
        print("   4. Copy API key dan simpan dengan aman")
    elif server_choice == "4":
        # Hugging Face API
        base_url = "https://api-inference.huggingface.co"
        api_url = "https://api-inference.huggingface.co"
        print("🌐 Menggunakan Hugging Face API...")
        print("⚠️  PERINGATAN: API ini mengalami masalah 404 Error")
        print("📖 Baca PANDUAN_HUGGING_FACE_ISSUE.md untuk detail")
        print("💡 Rekomendasi: Gunakan Groq API (opsi 2) atau Server Lokal (opsi 1)")
        print("💡 Cara mendapatkan Token:")
        print("   1. Kunjungi: https://huggingface.co/settings/tokens")
        print("   2. Login dengan akun Hugging Face")
        print("   3. Klik 'New token'")
        print("   4. Pilih 'Read' permission")
        print("   5. Copy token dan simpan dengan aman")
    else:
        print("❌ Pilihan tidak valid. Beralih ke server lokal...")
        base_url = "http://localhost:11434"
        api_url = "http://localhost:11434"
        server_choice = "1"
        print("🏠 Menggunakan server Ollama lokal...")
    
    # Cek koneksi ke server
    try:
        if server_choice == "1":
            # Server lokal
            print("🔄 Mencoba koneksi ke server lokal...")
            response = requests.get(f"{api_url}/api/tags", timeout=10)
            if response.status_code != 200:
                print("❌ Ollama tidak berjalan. Pastikan server Ollama sudah dijalankan.")
                print("💡 Jalankan 'ollama serve' di terminal terpisah untuk memulai server.")
                return
            models = response.json().get("models", [])
            print("✅ Terhubung ke server lokal")
        else:
            # Server online - gunakan API key dari konfigurasi
            if server_choice == "2":  # Groq
                api_key = GROQ_API_KEY
                provider = "groq"
                models = [{"name": model} for model in AVAILABLE_MODELS["groq"]]
            elif server_choice == "3":  # OpenAI
                api_key = OPENAI_API_KEY
                provider = "openai"
                models = [{"name": model} for model in AVAILABLE_MODELS["openai"]]
            elif server_choice == "4":  # Hugging Face
                api_key = HUGGINGFACE_API_KEY
                provider = "huggingface"
                models = [{"name": model} for model in AVAILABLE_MODELS["huggingface"]]
            
            # Cek apakah API key sudah dikonfigurasi
            if api_key == "your_huggingface_token_here" or api_key == "your_openai_api_key_here" or api_key == "your_groq_api_key_here" or not api_key:
                print(f"❌ API Key untuk {provider.upper()} belum dikonfigurasi.")
                print("💡 Silakan edit file config.py dan masukkan API key Anda.")
                print("🔄 Beralih ke server lokal...")
                base_url = "http://localhost:11434"
                api_url = "http://localhost:11434"
                server_choice = "1"
                # Coba koneksi ke server lokal
                response = requests.get(f"{api_url}/api/tags", timeout=10)
                if response.status_code != 200:
                    print("❌ Server lokal juga tidak berjalan.")
                    return
                models = response.json().get("models", [])
                print("✅ Terhubung ke server lokal sebagai fallback")
            else:
                print(f"✅ API Key {provider.upper()} ditemukan")
    except Exception as e:
        print(f"❌ Error saat menghubungi server: {str(e)}")
        print("💡 Pastikan koneksi internet stabil atau server lokal berjalan")
        return
    
    # Tampilkan model yang tersedia
    print("📚 Model yang tersedia:")
    for i, model in enumerate(models, 1):
        print(f"  {i}. {model['name']}")
    
    # Pilih model
    model_name = models[0]['name']  # Default: model pertama
    print(f"\n🔍 Menggunakan model: {model_name}")
    
    # Konfigurasi kecepatan - dioptimalkan untuk server online
    if server_choice == "1":
        # Optimasi untuk server online (lebih cepat)
        speed_options = {
            "num_ctx": 4096,       # Konteks lebih besar untuk server online
            "temperature": 0.3,    # Suhu lebih rendah untuk respons lebih cepat
            "top_p": 0.8,          # Top-p sampling
            "top_k": 40,           # Top-k sampling
            "repeat_penalty": 1.1, # Penalti pengulangan
            "stream": True         # Streaming untuk respons real-time
        }
    else:
        # Optimasi untuk server lokal
        speed_options = {
            "num_ctx": 2048,       # Konteks yang lebih kecil untuk kecepatan
            "num_gpu": 1,         # Gunakan 1 GPU
            "num_thread": 8,      # Gunakan lebih banyak thread CPU
            "temperature": 0.5,   # Suhu yang lebih rendah untuk respons lebih cepat
            "top_p": 0.7,         # Top-p sampling yang lebih rendah
            "top_k": 20,          # Top-k sampling yang lebih rendah
            "repeat_penalty": 1.1, # Penalti pengulangan
            "seed": 42            # Seed tetap untuk konsistensi
        }
    
    # Inisialisasi agen dengan opsi kecepatan
    print("\n🔄 Menginisialisasi AI Agent dengan optimasi kecepatan...")
    
    # Pilih implementasi berdasarkan server
    if server_choice == "1":
        # Server lokal
        agent = OllamaAgent(model=model_name, base_url=base_url, options=speed_options)
    else:
        # Server online
        agent = OnlineAIAgent(
            model=model_name, 
            base_url=base_url, 
            api_key=api_key, 
            provider=provider, 
            options=speed_options
        )
    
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
    print("\n🔄 Pilih mode:")
    print("  1. Mode normal (tanpa tools)")
    print("  2. Mode agentic (dengan tools)")
    
    mode = "2"  # Default: mode agentic
    
    # Pilih TTS
    if tts.enabled:
        print("\n🔊 Text-to-Speech:")
        print("  1. Aktifkan TTS (AI akan berbicara)")
        print("  2. Nonaktifkan TTS (hanya text)")
        print("  3. Lihat daftar voice tersedia")
        
        while True:
            tts_choice = input("Pilih TTS (1/2/3, default: 1): ").strip() or "1"
            if tts_choice in ["1", "2", "3"]:
                break
            else:
                print("❌ Pilihan tidak valid. Pilih 1, 2, atau 3.")
        
        if tts_choice == "1":
            tts.set_enabled(True)
        elif tts_choice == "2":
            tts.set_enabled(False)
        elif tts_choice == "3":
            tts.list_voices()
            # Tanya lagi setelah menampilkan voice
            while True:
                tts_choice2 = input("Pilih TTS (1/2, default: 1): ").strip() or "1"
                if tts_choice2 in ["1", "2"]:
                    break
                else:
                    print("❌ Pilihan tidak valid. Pilih 1 atau 2.")
            
            if tts_choice2 == "1":
                tts.set_enabled(True)
            else:
                tts.set_enabled(False)
    else:
        print("\n⚠️  Text-to-Speech tidak tersedia")
    
    # Mulai percakapan
    print("\n💬 Memulai percakapan. Ketik 'exit' untuk keluar.")
    print(f"\n🌐 Server: {base_url}")
    if tts.enabled:
        print("🔊 Text-to-Speech: AKTIF")
    else:
        print("🔊 Text-to-Speech: NONAKTIF")
    print("\nOptimasi kecepatan aktif dengan parameter:")
    for key, value in speed_options.items():
        print(f"  - {key}: {value}")
    print("\nSiap menerima perintah!")
    
    while True:
        user_input = input("\n👤 Anda: ")
        if user_input.lower() == "exit":
            break
            
        print("\n🤖 AI: ", end="")
        
        # Kumpulkan response lengkap untuk TTS
        full_response = ""
        
        try:
            if mode == "1":  # Mode normal
                # Gunakan streaming untuk respons real-time
                for chunk in agent.ask(user_input, stream=True):
                    print(chunk, end="", flush=True)
                    full_response += chunk
                print()  # Baris baru setelah selesai
            else:  # Mode agentic
                # Jalankan agen dengan tools - gunakan streaming juga
                for chunk in agent.ask(user_input, stream=True):
                    print(chunk, end="", flush=True)
                    full_response += chunk
                print()  # Baris baru setelah selesai
            
            # Ucapakan response jika TTS aktif
            if tts.enabled and full_response.strip():
                print("\n🔊 AI sedang berbicara...")
                tts.speak(full_response.strip())
                
        except Exception as e:
            print(f"\n❌ Error: {str(e)}")

if __name__ == "__main__":
    main()