# Research Plan: Error Extrapolation

## Phase 0: Motivation & Novelty Assessment

### Why This Research Matters
LLMs are increasingly used to process massive amounts of data (books, legal documents, meeting transcripts) that exceed human cognitive limits for real-time synthesis. Understanding how the quality and nature of their summaries degrade—or remain stable—as document length increases is critical for determining the reliability of AI-assisted knowledge work. If certain errors (e.g., hallucinations) scale faster than others (e.g., omissions), we can develop better mitigation strategies and understand the boundaries of AI "expertise" compared to humans.

### Gap in Existing Work
While papers like *BooookScore* and *FABLES* have evaluated book-length summarization, there is limited work that systematically plots the **scaling laws** of specific error types across a continuous range of lengths. Most studies focus on a single "long" regime (e.g., books) vs. "short" (e.g., news). We lack a clear "error extrapolation" curve that predicts at what length human-AI collaboration becomes mandatory or where AI reliability collapses entirely.

### Our Novel Contribution
We will systematically measure the growth rates of 5 distinct error categories (Omissions, Faithfulness, Coherence, Positional Bias, and Salience) across a log-scale of document lengths (2K to 128K tokens). This will allow us to identify "error cross-over points" where one type of failure begins to dominate the others. We will also test if these scaling trends persist into the >100K token regime where human verification is traditionally impossible.

### Experiment Justification
- **Experiment 1 (Length Scaling):** Measure error rates across 2K, 8K, 32K, and 128K tokens to establish scaling trends.
- **Experiment 2 (Positional Sensitivity):** Analyze where in the document errors are most likely to occur as length increases, testing the "Lost in the Middle" vs. "Positional Bias" hypotheses.
- **Experiment 3 (Model Comparison):** Compare a "Long-Context" model (GPT-4o) vs. a "Chunk-and-Combine" approach (Hierarchical Merging) to see if scaling trends are model-dependent or architectural.

---

## Phase 1: Planning

### Research Question
How do specific types of summarization errors (omissions, faithfulness, coherence, salience, and positional bias) scale with document length in LLMs, and do these trends hold in regimes beyond human processing capacity?

### Hypothesis Decomposition
1.  **H1 (Omission Scaling):** Omission errors will increase linearly with document length due to the increasing compression ratio.
2.  **H2 (Faithfulness Divergence):** Faithfulness errors (hallucinations) will increase super-linearly with length, as multi-hop reasoning becomes more complex and context becomes "diluted."
3.  **H3 (Coherence Stability):** Coherence errors will remain relatively stable for long-context models but will spike for chunking methods at segment boundaries.
4.  **H4 (Middle-Regime Collapse):** Positional bias (favoring start/end) will intensify as length increases, leading to a "U-shaped" error distribution that deepens with document length.

### Proposed Methodology

#### Approach
We will use a high-performing long-context model (GPT-4o) and a hierarchical summarization baseline. We will sample documents from **BookSum** and **GovReport**, truncating or selecting segments to create a length gradient. Errors will be evaluated using an "LLM-as-a-judge" pipeline based on the BooookScore and FABLES taxonomies.

#### Experimental Steps
1.  **Data Selection:** Sample 20 documents from BookSum/GovReport. For each, create versions of lengths: 2K, 8K, 32K, 128K (or max available).
2.  **Summary Generation:**
    *   Method A: Zero-shot long-context (GPT-4o).
    *   Method B: Hierarchical Merging (using BooookScore code).
3.  **Error Extraction:**
    *   Extract atomic claims from summaries (FABLES method).
    *   Identify omitted entities/events from source.
4.  **Error Classification:**
    *   Use GPT-4o to classify claims as Faithful, Unfaithful, or Omitted.
    *   Categorize hallucinations (mis-referencing, extrinsic, etc.).
5.  **Scaling Analysis:** Plot Error Rate vs. log(Length).

#### Baselines
- **Short-context baseline:** Summaries of 2K token segments.
- **Random selection baseline:** To check if "salience" is better than chance.

#### Evaluation Metrics
- **Error Density:** Number of errors per 100 words of summary.
- **Faithfulness Score:** % of faithful claims.
- **BooookScore:** Composite coherence score.
- **Positional Error Rate:** Error density as a function of relative position in the source.

### Expected Outcomes
We expect Omissions to be the dominant error type overall, but Faithfulness to show the most aggressive growth at extreme lengths. We expect GPT-4o to outperform Hierarchical Merging in coherence but potentially show more "hallucinations" in the middle of very long documents.

### Timeline and Milestones
- **Hour 1:** Setup & Data Prep.
- **Hour 2-3:** Implementation of generation and evaluation pipeline.
- **Hour 4-5:** Running experiments (Parallelized API calls).
- **Hour 6:** Analysis and Visualization.
- **Hour 7:** Final Documentation.

### Potential Challenges
- **API Costs:** Long context calls are expensive. Mitigation: Small sample size (N=20) but deep analysis.
- **Ground Truth:** Long documents are hard to verify. Mitigation: Use pre-annotated subsets from FABLES where possible, and use strong LLM-as-a-judge (GPT-4o).

### Success Criteria
Identification of a clear scaling law (e.g., $E \propto L^\alpha$) for at least 3 error types with $R^2 > 0.7$.
