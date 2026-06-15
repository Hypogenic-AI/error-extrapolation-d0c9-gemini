# Error Extrapolation: Scaling Laws in LLM Summarization

This project investigates how summarization error types (faithfulness, omissions, coherence) scale as document length increases from 2K to 64K tokens.

## Key Findings
- **Omission Errors Grow with Length:** As documents get longer, the model increasingly misses key events, especially in the middle of the document.
- **Faithfulness is Surprisingly Stable:** GPT-4o maintains ~90%+ faithfulness (factuality) even at 64K tokens, suggesting that "context dilution" affects coverage more than truthfulness.
- **Positional Bias Persists:** Errors and omissions are concentrated in the 40%-70% relative position range of the source document.
- **Hierarchical Merging vs. Direct:** Hierarchical methods capture more details but lose synthesis quality compared to direct long-context processing.

## Project Structure
- `src/`: Core logic for data loading, summarization, and evaluation.
- `results/`: Raw and processed experimental results.
- `figures/`: Visualizations of scaling trends and positional bias.
- `REPORT.md`: Detailed research report with quantitative analysis.

## How to Reproduce
1.  **Environment Setup:**
    ```bash
    uv venv
    source .venv/bin/activate
    uv pip install -r requirements.txt # or see pyproject.toml
    ```
2.  **Run Experiments:**
    ```bash
    export OPENAI_API_KEY=your_key
    python3 run_experiment.py
    ```
3.  **Run Analysis:**
    ```bash
    python3 src/analysis.py
    ```

## Evaluation Metrics
We use an LLM-as-a-judge pipeline:
- **Faithfulness:** Claim-level verification using GPT-4o.
- **Omissions:** Identification of major source items missing in summary.
- **Coherence:** Detection of narrative discontinuities (BooookScore taxonomy).

For full details, see [REPORT.md](REPORT.md).
