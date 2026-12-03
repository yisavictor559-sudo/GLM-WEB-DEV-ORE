import requests

# 1. Paste your Hugging Face token here
# IMPORTANT: Keep the "hf_" at the beginning!
HF_TOKEN = "YOUR_HF_TOKEN_HERE"

# 2. The API endpoint for a powerful open-source LLM (Mistral)
API_URL = "https://api-inference.huggingface.co/models/mistralai/Mistral-7B-Instruct-v0.2"
headers = {"Authorization": f"Bearer {HF_TOKEN}"}

def ask_llm(prompt):
    print(f"\nUser: {prompt}")
    print("AI is thinking...")
    
    payload = {
        "inputs": prompt,
        "parameters": {"max_new_tokens": 150, "return_full_text": False}
    }
    
    response = requests.post(API_URL, headers=headers, json=payload)
    
    if response.status_code == 200:
        result = response.json()
        answer = result[0]['generated_text'].strip()
        print(f"\nAI: {answer}")
    else:
        print(f"\nError: {response.status_code}")
        print(response.text)

# 3. Test it!
if __name__ == "__main__":
    if HF_TOKEN == "YOUR_HF_TOKEN_HERE":
        print("Please paste your Hugging Face token into the script first!")
    else:
        ask_llm("What is the capital of France?")