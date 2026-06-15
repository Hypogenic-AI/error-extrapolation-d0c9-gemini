# Literature Review: Error Extrapolation in LLM Summarization

## Overview
This research investigates how error types and rates in LLM-generated summaries scale with document length. Current literature (2021-2024) indicates that as documents move into "book-length" (>100K tokens) or even "long-context" (8K-100K tokens) regimes, the nature of errors shifts from basic fluency and repetition issues to complex coherence and faithfulness problems.

## Key Papers

### 1. BooookScore: A systematic exploration of book-length summarization (2023)
- **Contribution**: Identifies 8 types of coherence errors in hierarchical/incremental summarization of books.
- **Error Taxonomy**: Entity omission, Event omission, Causal omission, Discontinuity, Salience, Language, Inconsistency, Duplication.
- **Scaling Insight**: Omission errors are the most common. Hierarchical merging is generally more coherent but less detailed than incremental updating.
- **Metric**: Introduced BooookScore, an LLM-based metric for detecting these 8 error types.

### 2. FABLES: Evaluating faithfulness and content selection in book-length summarization (2024)
- **Contribution**: Conducts large-scale human evaluation of faithfulness on claims extracted from book-length summaries.
- **Error Taxonomy**: Claims related to Events, Character States, Cause/Effect, and High-level narrative. Omission typology: Characters, Events, Attributes, Relationships, Themes.
- **Scaling Insight**: Long-context models (Claude-3-Opus, GPT-4-Turbo) exhibit a positional bias, over-emphasizing content from the end of the book. Detection of unfaithful claims is much harder than entity-centric fact verification, often requiring multi-hop reasoning.

### 3. TofuEval: Evaluating Hallucinations on Topic-Focused Dialogue Summarization (2024)
- **Contribution**: Focuses on factual consistency in dialogues (MediaSum, MeetingBank).
- **Error Taxonomy**: Extrinsic Information, Mis-Referencing, Stating Opinion As Fact, Reasoning Error, Tense/Modality Error, Contradiction, Nuanced Meaning Shift.
- **Scaling Insight**: Larger models do not necessarily hallucinate less in complex dialogue domains. LLM-as-a-judge performs poorly compared to specialized metrics.

### 4. Efficient Attentions for Long Document Summarization (2021)
- **Contribution**: Introduces the **GovReport** dataset and **HEPOS** attention mechanism.
- **Relevance**: Provides a foundational long-document dataset for benchmarking.

## Synthesized Error Typology for Error Extrapolation

Based on the literature, I propose the following error categories to monitor as document length increases:

| Category | Description | Source |
|----------|-------------|--------|
| **Omissions** | Missing entities, events, or causal links. Frequency likely increases with length as summarizers compress more. | BooookScore, FABLES |
| **Faithfulness** | Hallucinations or mis-references. Multi-hop reasoning errors become more prevalent in longer contexts. | FABLES, TofuEval |
| **Coherence** | Discontinuities, sudden jumps in perspective. Unique to "chunk-and-combine" or very long context windows. | BooookScore |
| **Positional Bias** | Over-emphasis on start or end (Recency/Primacy effects). | FABLES |
| **Salience Errors** | Inclusion of trivial details at the expense of central plot points. | BooookScore |

## Recommendations for Experiment Design

1. **Dataset Choice**:
   - Use **BookSum** (Project Gutenberg) and **GovReport** for long-document baselines.
   - Use the **FABLES** and **TofuEval** methodology (claim extraction) for fine-grained error analysis.

2. **Error Detection**:
   - Implement **BooookScore** (LLM-based) but validate against specialized factuality metrics (e.g., SummaC, AlignScore) as suggested by TofuEval.
   - Use **atomic claim decomposition** for measuring faithfulness.

3. **Scaling Variables**:
   - Vary **document length** (from 1K to 100K+ tokens).
   - Vary **chunk size** in hierarchical/incremental workflows.
   - Compare **short-context window + chunking** vs. **long-context window**.
