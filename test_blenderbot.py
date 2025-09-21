#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script test untuk Hugging Face BlenderBot model
"""

import requests
import json
from config import HUGGINGFACE_API_KEY

def test_blenderbot_model():
    """Test Hugging Face BlenderBot model"""
    
    model = "facebook/blenderbot-400M-distill"
    question = "Halo, bagaimana kabar?"
    
    print("🤗 Testing Hugging Face BlenderBot Model...")
    print(f"Model: {model}")
    print(f"Question: {question}")
    print("="*50)
    
    url = f"https://api-inference.huggingface.co/models/{model}"
    headers = {
        "Authorization": f"Bearer {HUGGINGFACE_API_KEY}",
        "Content-Type": "application/json"
    }
    
    # Format khusus untuk BlenderBot
    prompt = f"Human: {question}\nBot:"
    
    print(f"Prompt: {prompt}")
    print("-" * 30)
    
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
    
    try:
        print("🔄 Mengirim request...")
        response = requests.post(url, json=data, headers=headers, timeout=60)
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Success!")
            print(f"Raw response: {result}")
            
            if isinstance(result, list) and len(result) > 0:
                generated_text = result[0].get('generated_text', '')
                print(f"Generated text: {generated_text}")
                
                # Clean up the response
                if 'Bot:' in generated_text:
                    bot_response = generated_text.split('Bot:')[-1].strip()
                    # Remove any remaining Human: or other prefixes
                    bot_response = bot_response.split('Human:')[0].strip()
                    print(f"Clean response: {bot_response}")
                else:
                    clean_response = generated_text.replace(prompt, '').strip()
                    print(f"Clean response: {clean_response}")
            else:
                print(f"Response: {str(result)}")
                
        elif response.status_code == 404:
            print("❌ Model tidak ditemukan")
        elif response.status_code == 503:
            print("⏳ Model sedang loading")
        elif response.status_code == 429:
            print("🚫 Rate limit")
        elif response.status_code == 401:
            print("🔑 API key tidak valid")
        else:
            print(f"❌ Error: {response.text}")
            
    except Exception as e:
        print(f"❌ Exception: {str(e)}")

if __name__ == "__main__":
    test_blenderbot_model()
