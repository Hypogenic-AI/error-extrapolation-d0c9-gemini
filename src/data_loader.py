import os
import json
import tiktoken
from datasets import load_from_disk
import random

def get_tokenizer(model_name="gpt-4"):
    try:
        return tiktoken.encoding_for_model(model_name)
    except:
        return tiktoken.get_encoding("cl100k_base")

def truncate_to_tokens(text, max_tokens, tokenizer):
    tokens = tokenizer.encode(text)
    if len(tokens) <= max_tokens:
        return text
    return tokenizer.decode(tokens[:max_tokens])

def load_govreport_samples(file_path):
    with open(file_path, 'r') as f:
        data = json.load(f)
    return data

def load_booksum_test(dir_path):
    ds = load_from_disk(dir_path)
    return ds

class ResearchDataLoader:
    def __init__(self, tokenizer_model="gpt-4o"):
        self.tokenizer = get_tokenizer(tokenizer_model)
        
    def prepare_length_variants(self, text, lengths=[2000, 8000, 32000, 128000]):
        variants = {}
        tokens = self.tokenizer.encode(text)
        num_tokens = len(tokens)
        
        for L in lengths:
            if num_tokens >= L:
                variants[L] = self.tokenizer.decode(tokens[:L])
            else:
                # If document is shorter, we might still include it or skip
                # For scaling, we want to see it at its natural length if it fits
                pass
        return variants

if __name__ == "__main__":
    loader = ResearchDataLoader()
    samples = load_govreport_samples("/workspaces/error-extrapolation-d0c9-gemini/datasets/samples/govreport_samples.json")
    print(f"Loaded {len(samples)} samples")
    for i, s in enumerate(samples):
        text = s['source']
        variants = loader.prepare_length_variants(text)
        print(f"Sample {i}: Variants available for lengths: {list(variants.keys())}")
