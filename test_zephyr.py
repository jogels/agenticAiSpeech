#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script test untuk Hugging Face Zephyr model
"""

import requests
import json
from config import HUGGINGFACE_API_KEY

def test_zephyr_model():
    """Test Hugging Face Zephyr model"""
    
    model = "HuggingFaceH4/zephyr-7b-alpha"
    question = "Halo, bagaimana kabar?"
    
    print("🤗 Testing Hugging Face Zephyr Model...")
    print(f"Model: {model}")
    print(f"Question: {question}")
    print("="*50)
    
    url = f"https://api-inference.huggingface.co/models/{model}"
    headers = {
        "Authorization": f"Bearer {HUGGINGFACE_API_KEY}",
        "Content-Type": "application/json"
    }
    
    # Format khusus untuk Zephyr
    messages = [
        {"role": "system", "content": "Kamu adalah asisten AI yang membantu."},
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
    
    print(f"Prompt: {prompt}")
    print("-" * 30)
    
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
                if '<|assistant|>' in generated_text:
                    response_text = generated_text.split('<|assistant|>')[-1].strip()
                    response_text = response_text.replace('</s>', '').strip()
                    print(f"Clean response: {response_text}")
                else:
                    print(f"Clean response: {generated_text.strip()}")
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
    test_zephyr_model()
