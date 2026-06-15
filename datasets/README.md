# Downloaded Datasets

This directory contains datasets for the research project. Data files are NOT committed to git due to size.

## 1. BookSum
- **Source**: `kmfoda/booksum` on HuggingFace
- **Description**: Dataset for book-length summarization.
- **Loading**:
  ```python
  from datasets import load_from_disk
  ds = load_from_disk("datasets/BookSum")
  ```

## 2. GovReport
- **Source**: `ccdv/govreport-summarization` on HuggingFace
- **Description**: Government reports with long summaries.
- **Loading**:
  ```python
  from datasets import load_from_disk
  ds = load_from_disk("datasets/GovReport")
  ```

## 3. TofuEval
- **Source**: [tofueval GitHub](https://github.com/amazon-science/tofueval)
- **Description**: Factual consistency evaluation for topic-focused dialogue summarization.
- **Files**: `mediasum_factual_eval_test.csv`, `meetingbank_factual_eval_test.csv`, etc.
- **Loading**:
  ```python
  import pandas as pd
  df = pd.read_csv("datasets/TofuEval/mediasum_factual_eval_test.csv")
  ```

## 4. FABLES
- **Source**: [FABLES GitHub](https://github.com/mungg/FABLES)
- **Description**: Faithfulness annotations for book-length summarization.
- **Loading**:
  ```python
  import json
  with open("datasets/FABLES/FABLES.json", "r") as f:
      data = json.load(f)
  ```

## 5. BooookScore (Sample)
- **Source**: [BooookScore GitHub](https://github.com/lilakk/BooookScore)
- **Description**: Sample data for BooookScore metric.
- **Loading**:
  ```python
  import pickle
  with open("datasets/BooookScore/example_all_books.pkl", "rb") as f:
      data = pickle.load(f)
  ```

## 6. InstruSum (Code only, gated on HF)
- **Source**: [InstruSum GitHub](https://github.com/yale-nlp/InstruSum)
- **Description**: Benchmarking instruction controllable summarization.
- **Note**: The HF dataset `Salesforce/InstruSum` is gated. Use the cloned repo in `code/InstruSum` for prompts and evaluation logic.
