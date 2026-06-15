# Resources Catalog

## Summary
This document catalogs all resources gathered for the research project "Error Extrapolation", including papers, datasets, and code repositories.

## Papers
Total papers downloaded: 5

| Title | Authors | Year | File | Key Info |
|-------|---------|------|------|----------|
| BooookScore | Chang et al. | 2023 | papers/2310.00785_BooookScore.pdf | 8 coherence error types in book-length sum. |
| TofuEval | Tang et al. | 2024 | papers/2402.13249_TofuEval.pdf | Hallucinations in topic-focused dialogue. |
| FABLES | Kim et al. | 2024 | papers/2404.01261_FABLES.pdf | Faithfulness in book summaries. |
| InstruSum | Liu et al. | 2023 | papers/2311.09184_InstruSum.pdf | Instruction-controllable sum. benchmark. |
| GovReport | Huang et al. | 2021 | papers/2104.02112_GovReport.pdf | Long-doc summarization dataset. |

## Datasets
Total datasets downloaded: 5

| Name | Source | Size | Task | Location | Notes |
|------|--------|------|------|----------|-------|
| BookSum | kmfoda/booksum (HF) | 12K samples | Book Summarization | datasets/BookSum | Standard book-length dataset. |
| GovReport | ccdv/govreport (HF) | 19K samples | Report Summarization | datasets/GovReport | Government reports. |
| TofuEval | tofueval (GitHub) | 1.5K summaries | Factuality Evaluation | datasets/TofuEval | Dialogue domain. |
| FABLES | FABLES (GitHub) | 3.1K claims | Faithfulness Evaluation | datasets/FABLES | Book domain. |
| BooookScore | BooookScore (GitHub) | Sample | Coherence Evaluation | datasets/BooookScore | Coherence error examples. |

## Code Repositories
Total repositories cloned: 4

| Name | URL | Purpose | Location | Notes |
|------|-----|---------|----------|-------|
| BooookScore | github.com/lilakk/BooookScore | Coherence Metric | code/BooookScore/ | Hierarchical/Incremental workflow. |
| TofuEval | github.com/amazon-science/tofueval | Factuality Evaluation | code/tofueval/ | Dialogue summarization. |
| FABLES | github.com/mungg/FABLES | Faithfulness Evaluation | code/FABLES/ | Claim-level verification. |
| InstruSum | github.com/yale-nlp/InstruSum | Instruction Benchmark | code/InstruSum/ | System prompts and evaluations. |

## Recommendations for Experiment Design

1. **Primary dataset**: **BookSum** and **GovReport** for source documents; **FABLES** for human-annotated ground truth on errors.
2. **Baseline methods**: Use **Hierarchical Merging** and **Incremental Updating** from BooookScore.
3. **Evaluation metrics**:
   - **BooookScore** for coherence.
   - **Claim-level Faithfulness** (using Claude-3-Opus or GPT-4-Turbo as raters) for factuality.
   - Specialized metrics like **SummaC** or **AlignScore** (from TofuEval recommendation).
4. **Code to reuse**: `code/BooookScore/summarize.py` for generating summaries and `code/FABLES/scripts/extract_claims.py` for claim-level analysis.
