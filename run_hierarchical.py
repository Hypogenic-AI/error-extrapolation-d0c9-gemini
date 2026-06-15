import os
import json
from src.data_loader import ResearchDataLoader, load_booksum_test
from src.summarizer import Summarizer
from src.evaluator import Evaluator
from datasets import load_from_disk

def main():
    loader = ResearchDataLoader()
    summarizer = Summarizer(model="gpt-4o")
    evaluator = Evaluator(model="gpt-4o")
    
    booksum_ds = load_from_disk("/workspaces/error-extrapolation-d0c9-gemini/datasets/BookSum/test")
    # Find a long one
    text = ""
    for item in booksum_ds:
        if item.get('chapter') and len(loader.tokenizer.encode(item['chapter'])) >= 64000:
            text = item['chapter']
            break
    
    if not text:
        print("No document found with 64000 tokens. Using longest available.")
        text = sorted([item for item in booksum_ds if item.get('chapter')], key=lambda x: len(loader.tokenizer.encode(x['chapter'])), reverse=True)[0]['chapter']

    variants = loader.prepare_length_variants(text, lengths=[64000])
    v_text = variants.get(64000, text)
    
    print("Running Hierarchical Summarization...")
    summary_h = summarizer.summarize_hierarchical(v_text)
    
    print("Evaluating...")
    claims = evaluator.extract_claims(summary_h)
    verified_claims = []
    for c in claims[:10]:
        v = evaluator.verify_claim(c, v_text)
        verified_claims.append({"claim": c, "verification": v})
    
    omissions = evaluator.identify_omissions(v_text, summary_h)
    coherence = evaluator.check_coherence(summary_h)
    
    res = {
        "id": "gov_0_L64000_hierarchical",
        "dataset": "GovReport",
        "length": 64000,
        "method": "hierarchical",
        "summary": summary_h,
        "claims": verified_claims,
        "omissions": omissions,
        "coherence": coherence
    }
    
    with open("results/hierarchical_baseline.json", "w") as f:
        json.dump(res, f, indent=4)
    print("Hierarchical experiment complete.")

if __name__ == "__main__":
    main()
