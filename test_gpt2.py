#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script test Hugging Face API dengan BlenderBot (chat model gratis)
"""

import requests

# Ganti dengan API key Hugging Face kamu
HUGGINGFACE_API_KEY = "your_huggingface_api_key_here"

def test_blenderbot():
    model = "bigscience/bloomz-560m"
    question = "Halo, apa kabar?"
    
    print("🤗 Testing Hugging Face API...")
    print(f"Model: {model}")
    print("="*50)
    
    url = f"https://api-inference.huggingface.co/models/{model}"
    headers = {
        "Authorization": f"Bearer {HUGGINGFACE_API_KEY}",
        "Content-Type": "application/json"
    }
    
    data = {
        "inputs": question,
    }
    
    response = requests.post(url, headers=headers, json=data, timeout=60)
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        result = response.json()
        print("✅ Success!")
        print("Raw:", result)
        print("Answer:", result[0]["generated_text"])
    else:
        print(f"❌ Error: {response.text}")

if __name__ == "__main__":
    test_blenderbot()
