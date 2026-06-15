import os
import json
import tqdm
import tiktoken
from src.data_loader import ResearchDataLoader, load_booksum_test
from src.summarizer import Summarizer
from src.evaluator import Evaluator
from datasets import load_from_disk

def main():
    loader = ResearchDataLoader()
    summarizer = Summarizer(model="gpt-4o")
    evaluator = Evaluator(model="gpt-4o")
    
    # Target lengths
    lengths = [2000, 8000, 32000, 64000]
    
    # Samples
    all_experiments = []
    
    # 1. GovReport Samples (from disk)
    gov_ds = load_from_disk("/workspaces/error-extrapolation-d0c9-gemini/datasets/GovReport/test")
    # Filter for long reports
    long_govs = [item for item in gov_ds if len(loader.tokenizer.encode(item['report'])) >= 64000]
    if not long_govs:
        # Fallback to whatever is longest
        long_govs = sorted(gov_ds, key=lambda x: len(loader.tokenizer.encode(x['report'])), reverse=True)
    
    for i, s in enumerate(long_govs[:3]):
        text = s['report']
        variants = loader.prepare_length_variants(text, lengths=lengths)
        for L, v_text in variants.items():
            all_experiments.append({
                "id": f"gov_{i}_L{L}",
                "dataset": "GovReport",
                "length": L,
                "text": v_text
            })
            
    # 2. BookSum Samples (from disk)
    booksum_ds = load_from_disk("/workspaces/error-extrapolation-d0c9-gemini/datasets/BookSum/test")
    # Filter for long enough chapters and non-null content
    long_chapters = [item for item in booksum_ds if item.get('chapter') is not None and len(loader.tokenizer.encode(item['chapter'])) >= 64000]
    if not long_chapters:
         long_chapters = sorted([item for item in booksum_ds if item.get('chapter') is not None], key=lambda x: len(loader.tokenizer.encode(x['chapter'])), reverse=True)
         
    for i, s in enumerate(long_chapters[:2]):
        text = s['chapter']
        variants = loader.prepare_length_variants(text, lengths=lengths)
        for L, v_text in variants.items():
            all_experiments.append({
                "id": f"booksum_{i}_L{L}",
                "dataset": "BookSum",
                "length": L,
                "text": v_text
            })

    print(f"Total experiments to run: {len(all_experiments)}")
    results_file = "results/raw_results.jsonl"
    
    existing_ids = set()
    if os.path.exists(results_file):
        with open(results_file, "r") as f:
            for line in f:
                try:
                    existing_ids.add(json.loads(line)["id"])
                except:
                    pass

    with open(results_file, "a") as f:
        for exp in tqdm.tqdm(all_experiments):
            if exp["id"] in existing_ids:
                print(f"Skipping {exp['id']} (already done)")
                continue
            
            print(f"\nRunning {exp['id']}...")
            
            # Generate Summary
            summary = summarizer.summarize_direct(exp['text'])
            
            # Evaluate
            print(f"Evaluating {exp['id']}...")
            claims = evaluator.extract_claims(summary)
            
            verified_claims = []
            for c in claims[:10]: # Cap at 10 claims for cost/speed
                v = evaluator.verify_claim(c, exp['text'])
                verified_claims.append({"claim": c, "verification": v})
            
            omissions = evaluator.identify_omissions(exp['text'], summary)
            coherence = evaluator.check_coherence(summary)
            
            # Positional Analysis of Omissions
            for o in omissions:
                item = o['item']
                idx = exp['text'].find(item[:50])
                if idx != -1:
                    o['rel_pos'] = idx / len(exp['text'])
                else:
                    o['rel_pos'] = None

            res = {
                "id": exp['id'],
                "dataset": exp['dataset'],
                "length": exp['length'],
                "summary": summary,
                "claims": verified_claims,
                "omissions": omissions,
                "coherence": coherence
            }
            
            f.write(json.dumps(res) + "\n")
            f.flush()

if __name__ == "__main__":
    main()
