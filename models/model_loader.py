from transformers import AutoModelForCausalLM, AutoTokenizer
import torch
from config import MODEL_NAME

def load_model():
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

    model = AutoModelForCausalLM.from_pretrained(
        MODEL_NAME,
        output_attentions=True
    )

    model.eval()

    return model, tokenizer
