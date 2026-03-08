# Save this as setup_model.py
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig
import os
from dotenv import load_dotenv


load_dotenv()

MODEL_ID = "google/gemma-2b-it"
# Recommended: Set HF_TOKEN in your environment or replace here
try :
    hf_token = os.getenv("HF_TOKEN")
except Exception as e:
    print(f"Error: {e}")
    exit(1)
def download_and_verify():
    print(f"--- Starting Download: {MODEL_ID} ---")
    
    # 4-bit Quantization Config
    bnb_config = BitsAndBytesConfig(    
        load_in_4bit=True,
        bnb_4bit_use_double_quant=True,
        bnb_4bit_quant_type="nf4",
        bnb_4bit_compute_dtype=torch.bfloat16
    )

    try:
        # Download Tokenizer
        tokenizer = AutoTokenizer.from_pretrained(MODEL_ID, token=hf_token)
        
        # Download Model (This will take a few GBs of space)
        # Note: On CPU-only Mac, quantization might behave differently than on GPU.
        # We will use 'auto' to let Transformers handle the mapping.
        model = AutoModelForCausalLM.from_pretrained(
            MODEL_ID,
            quantization_config=bnb_config,
            device_map="auto",
            use_auth_token=hf_token
        )
        
        print("--- Success: Model and Tokenizer downloaded and loaded ---")
        
        # Test Generation
        input_text = "What is a portfolio chatbot?"
        inputs = tokenizer(input_text, return_tensors="pt").to(model.device)
        outputs = model.generate(**inputs, max_new_tokens=20)
        print("Test Output:", tokenizer.decode(outputs[0], skip_special_tokens=True))
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    download_and_verify()
