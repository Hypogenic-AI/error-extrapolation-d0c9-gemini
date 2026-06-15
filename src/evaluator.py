import os
import json
from openai import OpenAI
from tenacity import retry, wait_exponential, stop_after_attempt
import re

class Evaluator:
    def __init__(self, model="gpt-4o", api_key=None):
        self.model = model
        self.client = OpenAI(api_key=api_key or os.environ.get("OPENAI_API_KEY"))

    @retry(wait=wait_exponential(min=1, max=60), stop=stop_after_attempt(5))
    def extract_claims(self, summary):
        prompt = f"""Break down the following summary into a list of atomic claims. 
        An atomic claim is a single statement of fact.
        Return the result as a JSON list of strings.
        
        Summary:
        {summary}
        
        Claims:"""
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are a precise linguistic analyst."},
                {"role": "user", "content": prompt}
            ],
            response_format={"type": "json_object"}
        )
        content = response.choices[0].message.content
        try:
            data = json.loads(content)
            if isinstance(data, dict) and "claims" in data:
                return data["claims"]
            elif isinstance(data, list):
                return data
            else:
                return list(data.values())[0]
        except:
            return []

    @retry(wait=wait_exponential(min=1, max=60), stop=stop_after_attempt(5))
    def verify_claim(self, claim, source):
        # Using a subset of source if it's too long might be necessary, 
        # but GPT-4o has 128k context, so we can pass the whole thing if it fits.
        prompt = f"""Verify the following claim against the source document.
        State if the claim is 'Faithful', 'Unfaithful', or 'Partially Faithful'.
        Provide a brief reason.
        Return as JSON: {{"status": "...", "reason": "..."}}
        
        Source:
        {source[:100000]} # Truncate slightly to be safe
        
        Claim:
        {claim}
        
        Verification:"""
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are a rigorous fact-checker."},
                {"role": "user", "content": prompt}
            ],
            response_format={"type": "json_object"}
        )
        return json.loads(response.choices[0].message.content)

    @retry(wait=wait_exponential(min=1, max=60), stop=stop_after_attempt(5))
    def check_coherence(self, summary):
        # BooookScore inspired check
        prompt = f"""Evaluate the following summary for coherence errors. 
        Identify instances of:
        1. Entity Discontinuity (referring to entities without introduction)
        2. Event Discontinuity (sudden jumps in narrative)
        3. Causal Omission (missing links between events)
        4. Inconsistency (contradicting previous parts of the summary)
        
        Return a list of errors found. If none, return an empty list.
        Return as JSON: {{"errors": [{{"type": "...", "description": "..."}}]}}
        
        Summary:
        {summary}
        
        Evaluation:"""
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are an expert editor focused on narrative coherence."},
                {"role": "user", "content": prompt}
            ],
            response_format={"type": "json_object"}
        )
        return json.loads(response.choices[0].message.content).get("errors", [])

    @retry(wait=wait_exponential(min=1, max=60), stop=stop_after_attempt(5))
    def identify_omissions(self, source, summary):
        prompt = f"""Compare the source document and the summary. 
        Identify key major events or entities from the source that are missing from the summary.
        Ignore minor details; focus on things essential to the main narrative/argument.
        
        Return as JSON: {{"omissions": [{{"item": "...", "importance": "high/medium"}}]}}
        
        Source (truncated):
        {source[:50000]}
        
        Summary:
        {summary}
        
        Omissions:"""
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are an expert at identifying missing information in summaries."},
                {"role": "user", "content": prompt}
            ],
            response_format={"type": "json_object"}
        )
        return json.loads(response.choices[0].message.content).get("omissions", [])

if __name__ == "__main__":
    pass
