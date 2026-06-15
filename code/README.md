# Cloned Repositories

This directory contains the source code for the benchmarks and metrics used in the literature.

## 1. BooookScore
- **URL**: https://github.com/lilakk/BooookScore
- **Purpose**: Implements the BooookScore metric and book-length summarization workflows (hierarchical and incremental).
- **Location**: `code/BooookScore/`
- **Key Files**: 
  - `booook_score.py`: Main metric implementation.
  - `summarize.py`: Summarization script.

## 2. TofuEval
- **URL**: https://github.com/amazon-science/tofueval
- **Purpose**: Evaluation of hallucinations in topic-focused dialogue summarization.
- **Location**: `code/tofueval/`
- **Key Files**:
  - `factual_consistency/`: Contains dev/test splits with human annotations.
  - `evaluation/`: Scripts for evaluating factuality.

## 3. FABLES
- **URL**: https://github.com/mungg/FABLES
- **Purpose**: Evaluation of faithfulness and content selection in book-length summarization.
- **Location**: `code/FABLES/`
- **Key Files**:
  - `data/FABLES.json.zip`: Dataset (unzipped to `datasets/FABLES/`).
  - `scripts/`: Evaluation and claim extraction scripts.

## 4. InstruSum
- **URL**: https://github.com/yale-nlp/InstruSum
- **Purpose**: Benchmarking instruction controllable summarization.
- **Location**: `code/InstruSum/`
- **Key Files**:
  - `prompts/`: Instructions used for different systems.
  - `demo.ipynb`: Exploration of the dataset.
