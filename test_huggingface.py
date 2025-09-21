#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script test untuk Hugging Face API
"""

import requests
import json
from config import HUGGINGFACE_API_KEY

def test_huggingface_api():
    """Test Hugging Face API dengan berbagai model"""
    
    # Model yang akan dicoba (model yang lebih sederhana)
    models_to_test = [
        "gpt2",
        "distilgpt2",
        "microsoft/DialoGPT-small",
        "facebook/blenderbot-400M-distill"
    ]
    
    # Test question
    question = "Halo, bagaimana kabar?"
    
    print("🤗 Testing Hugging Face API...")
    print(f"Question: {question}")
    print("="*50)
    
    for model in models_to_test:
        print(f"\n🔍 Testing model: {model}")
        
        # Coba beberapa endpoint yang berbeda
        endpoints = [
            f"https://api-inference.huggingface.co/models/{model}",
            f"https://api-inference.huggingface.co/pipeline/text-generation/{model}",
            f"https://api-inference.huggingface.co/pipeline/conversational/{model}"
        ]
        headers = {
            "Authorization": f"Bearer {HUGGINGFACE_API_KEY}",
            "Content-Type": "application/json"
        }
        
        # Coba beberapa format prompt
        prompts = [
            f"User: {question}\nBot:",
            f"Human: {question}\nAssistant:",
            question
        ]
        
        for endpoint in endpoints:
            print(f"  Endpoint: {endpoint}")
            
            for i, prompt in enumerate(prompts):
                print(f"    Prompt {i+1}: {prompt[:30]}...")
                
                data = {
                    "inputs": prompt,
                    "parameters": {
                        "max_length": 100,
                        "temperature": 0.7,
                        "do_sample": True
                    }
                }
                
                try:
                    response = requests.post(endpoint, json=data, headers=headers, timeout=30)
                    print(f"    Status: {response.status_code}")
                    
                    if response.status_code == 200:
                        result = response.json()
                        print(f"    ✅ Success!")
                        if isinstance(result, list) and len(result) > 0:
                            generated = result[0].get('generated_text', '')
                            print(f"    Response: {generated[:100]}...")
                        else:
                            print(f"    Response: {str(result)[:100]}...")
                        break  # Berhasil, lanjut ke model berikutnya
                    elif response.status_code == 404:
                        print(f"    ❌ Model tidak ditemukan")
                    elif response.status_code == 503:
                        print(f"    ⏳ Model sedang loading")
                    elif response.status_code == 429:
                        print(f"    🚫 Rate limit")
                    else:
                        print(f"    ❌ Error: {response.text[:100]}...")
                        
                except Exception as e:
                    print(f"    ❌ Exception: {str(e)}")
            
            if response.status_code == 200:
                break  # Berhasil, lanjut ke model berikutnya
        
        print("-" * 30)

if __name__ == "__main__":
    test_huggingface_api()
