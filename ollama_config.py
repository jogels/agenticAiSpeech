# Konfigurasi untuk Ollama API

# Konfigurasi default (seimbang antara kualitas dan kecepatan)
DEFAULT_CONFIG = {
    "num_ctx": 4096,      # Konteks yang lebih besar
    "num_gpu": 1,        # Gunakan 1 GPU
    "num_thread": 4,     # Gunakan 4 thread CPU
    "temperature": 0.7,   # Suhu yang lebih rendah untuk respons lebih deterministik
    "top_p": 0.9,        # Top-p sampling
    "top_k": 40,         # Top-k sampling
    "repeat_penalty": 1.1 # Penalti pengulangan
}

# Konfigurasi untuk kecepatan maksimal
FAST_CONFIG = {
    "num_ctx": 2048,       # Konteks yang lebih kecil untuk kecepatan
    "num_gpu": 1,         # Gunakan 1 GPU
    "num_thread": 8,      # Gunakan lebih banyak thread CPU
    "temperature": 0.5,   # Suhu yang lebih rendah untuk respons lebih cepat
    "top_p": 0.7,         # Top-p sampling yang lebih rendah
    "top_k": 20,          # Top-k sampling yang lebih rendah
    "repeat_penalty": 1.1, # Penalti pengulangan
    "seed": 42            # Seed tetap untuk konsistensi
}

# Konfigurasi untuk kualitas maksimal (lebih lambat)
QUALITY_CONFIG = {
    "num_ctx": 8192,      # Konteks yang sangat besar
    "num_gpu": 1,        # Gunakan 1 GPU
    "num_thread": 4,     # Gunakan 4 thread CPU
    "temperature": 0.8,   # Suhu yang lebih tinggi untuk kreativitas
    "top_p": 0.95,       # Top-p sampling yang lebih tinggi
    "top_k": 60,         # Top-k sampling yang lebih tinggi
    "repeat_penalty": 1.05 # Penalti pengulangan yang lebih rendah
}

# Konfigurasi untuk perangkat dengan spesifikasi rendah
LOW_RESOURCE_CONFIG = {
    "num_ctx": 1024,      # Konteks yang sangat kecil
    "num_gpu": 0,        # Tidak menggunakan GPU
    "num_thread": 2,     # Gunakan sedikit thread CPU
    "temperature": 0.5,   # Suhu yang lebih rendah
    "top_p": 0.7,        # Top-p sampling yang lebih rendah
    "top_k": 20,         # Top-k sampling yang lebih rendah
    "repeat_penalty": 1.1 # Penalti pengulangan
}

# Fungsi untuk mendapatkan konfigurasi berdasarkan mode
def get_config(mode="default"):
    """
    Mendapatkan konfigurasi Ollama berdasarkan mode.
    
    Args:
        mode (str): Mode konfigurasi ("default", "fast", "quality", "low_resource")
        
    Returns:
        dict: Konfigurasi Ollama
    """
    configs = {
        "default": DEFAULT_CONFIG,
        "fast": FAST_CONFIG,
        "quality": QUALITY_CONFIG,
        "low_resource": LOW_RESOURCE_CONFIG
    }
    
    return configs.get(mode.lower(), DEFAULT_CONFIG)