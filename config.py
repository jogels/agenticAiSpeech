# File konfigurasi untuk API keys
# JANGAN commit file ini ke repository public!

# Hugging Face API Configuration
HUGGINGFACE_API_KEY = "your_huggingface_api_key_here"

# OpenAI API Configuration (opsional)
OPENAI_API_KEY = "your_openai_api_key_here"

# Groq API Configuration (opsional)
GROQ_API_KEY = "your_groq_api_key_here"

# Default model untuk setiap provider
DEFAULT_MODELS = {
    "huggingface": "gpt2",
    "openai": "gpt-3.5-turbo",
    "groq": "llama3-8b-8192"
}

# Model yang tersedia untuk setiap provider
AVAILABLE_MODELS = {
    "huggingface": [
        "gpt2",
        "distilgpt2",
        "microsoft/DialoGPT-small",
        "microsoft/DialoGPT-medium",
        "facebook/blenderbot-400M-distill",
        "facebook/blenderbot-1B-distill",
        "HuggingFaceH4/zephyr-7b-alpha",
        "HuggingFaceH4/zephyr-7b-beta"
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
