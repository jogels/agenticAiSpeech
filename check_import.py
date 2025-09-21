import sys
import os

print("Memeriksa import OllamaAgent...")

try:
    sys.path.append(os.path.dirname(os.path.abspath(__file__)))
    from test import OllamaAgent
    print("✅ Import berhasil!")
except Exception as e:
    print(f"❌ Error: {str(e)}")