import requests
try:
    response = requests.get("http://localhost:11434/api/tags")
    print("Ollama berjalan dengan baik!")
    print(response.json())
except requests.exceptions.RequestException:
    print("Ollama tidak berjalan. Pastikan server Ollama sudah dijalankan.")