import os
from openai import OpenAI
from tenacity import retry, wait_exponential, stop_after_attempt
import tiktoken

class Summarizer:
    def __init__(self, model="gpt-4o", api_key=None):
        self.model = model
        self.client = OpenAI(api_key=api_key or os.environ.get("OPENAI_API_KEY"))
        self.tokenizer = tiktoken.encoding_for_model("gpt-4o")

    @retry(wait=wait_exponential(min=1, max=60), stop=stop_after_attempt(5))
    def summarize_direct(self, text, max_summary_tokens=1000):
        prompt = f"""Summarize the following document. Focus on the main events, entities, and causal relationships. 
        Your summary should be approximately {max_summary_tokens} tokens long.
        
        Document:
        {text}
        
        Summary:"""
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are a professional summarizer specialized in long documents."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=max_summary_tokens + 200,
            temperature=0
        )
        return response.choices[0].message.content

    def summarize_hierarchical(self, text, chunk_size=8000, max_summary_tokens=1000):
        # Simplification of BooookScore hierarchical approach
        tokens = self.tokenizer.encode(text)
        chunks = [tokens[i:i + chunk_size] for i in range(0, len(tokens), chunk_size)]
        chunk_texts = [self.tokenizer.decode(c) for c in chunks]
        
        chunk_summaries = []
        for i, ct in enumerate(chunk_texts):
            print(f"Summarizing chunk {i+1}/{len(chunk_texts)}...")
            s = self.summarize_direct(ct, max_summary_tokens=500)
            chunk_summaries.append(s)
        
        combined_summaries = "\n\n".join(chunk_summaries)
        print("Merging chunk summaries...")
        final_summary = self.summarize_direct(combined_summaries, max_summary_tokens=max_summary_tokens)
        return final_summary

if __name__ == "__main__":
    # Test with a small string if needed
    pass
