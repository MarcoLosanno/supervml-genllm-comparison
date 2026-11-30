# Beyond Hype: When Does Supervised Machine Learning Win Over Generative LLMs for Data Annotation?

Code and results for the paper *Beyond Hype: When Does Supervised Machine Learning Win Over Generative LLMs for Data Annotation?* (manuscript under review).

> This repository has been anonymised for peer review. Author information will be added after the review process.

## Overview

Large Language Models (LLMs) are increasingly used in technology management research to annotate textual data and operationalise theoretical constructs. This repository contains the code used to compare **fine-tuned supervised models** with **generative LLMs** (zero-shot and few-shot prompting) on four theory-driven annotation tasks, and to test how the characteristics of the annotated training data affect the performance of supervised models relative to generative LLMs.

The study addresses three research questions:

- **RQ1.** How much annotated training data do supervised machine learning models require to match or outperform generative LLMs in theory-driven text annotation?
- **RQ2.** How does the textual diversity of training data influence the performance of supervised machine learning models relative to generative LLMs?
- **RQ3.** How does the class balance of training data influence the performance of supervised machine learning models relative to generative LLMs?

## Datasets

The four datasets come from previously published studies. Each was split into training (80%) and test (20%) sets.

| Dataset | Source | Text | Construct | Obs. | Train | Test |
|---|---|---|---|---:|---:|---:|
| AI Patent (`miric`) | [Miric et al. (2023)](https://doi.org/10.1002/smj.3441) | Patent abstracts | AI-related technology | 4,000 | 3,200 | 800 |
| Social Benefit Kickstarter (`carlson`) | [Carlson & Burbano (2026)](https://doi.org/10.1002/smj.70023) | Campaign descriptions | Perceived social benefit | 3,068 | 2,454 | 614 |
| CEO Duality Proxy (`harrison`) | [Harrison et al. (2023)](https://doi.org/10.1002/smj.3480) | Proxy statements | CEO duality | 2,024 | 1,619 | 405 |
| Commercial Potential (`masclans`) | [Masclans et al. (2025)](https://doi.org/10.1002/smj.3720) | Paper abstracts | Paper cited by patents | 10,000 | 8,000 | 2,000 |

If you use these data, please also cite the original studies.

## Models

| Approach | Strategy | Models |
|---|---|---|
| Supervised ML | Fine-tuning | Longformer-base, BigBird-base |
| Generative LLMs | Zero-shot and few-shot prompting | GPT-4o, GPT-4o mini, Llama 3.1 (8B-Instruct) |

## Experiments

1. **Baseline**: supervised models fine-tuned on the full training set vs. the six generative configurations.
2. **Data quantity (RQ1)**: training subsets from 10% to 100% of the training set (step 10%), 10 random samples each.
3. **Data diversity (RQ2)**: 10 overlapping windows of 500 observations along the TF-IDF cosine-dissimilarity distribution, 10 random samples each.
4. **Class balance (RQ3)**: 9 class ratios from 10:90 to 90:10 at fixed training size, 10 random samples each.

All models are evaluated on the same held-out test set using weighted precision, recall and F1-score.

## Repository structure

```
.
├── 01-supervml_finetuning.py     # Fine-tuning and evaluation of the supervised models
├── 02-genllm_prediction.py       # Zero-shot and few-shot annotation with generative LLMs
├── prompts.py                    # Prompts used for each dataset (also in Appendix A of the paper)
├── requirements.txt
└── data
    ├── input                     # Train/test splits of the four datasets
    ├── wip                       # Training/validation subsets used in the three experiments
    │   ├── <dataset>_datasets_train-quantity          # e.g. carlson_010_01_train.csv (10% of training set, sample 01)
    │   ├── <dataset>_datasets_train-diversity-groups  # e.g. carlson_w01_01_train.csv (window 1, sample 01)
    │   └── <dataset>_datasets_train-classratio        # e.g. carlson_class1-10_class0-90_01_train.csv (10:90, sample 01)
    └── output
        ├── test_genllm_results            # Baseline: generative LLMs (zero-/few-shot)
        ├── test_quantity_results          # Experiment 1: data quantity
        ├── test_diversity-groups_results  # Experiment 2: data diversity
        └── test_classratio_results        # Experiment 3: class balance
```

Result files are named `<dataset>_test_<experiment>_results_<model>.xlsx`.

## Installation

The code was developed with Python 3.10.

```bash
# Download the repository and move into its folder
cd <repository-folder>
python3.10 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Running the GPT-4o models requires an OpenAI API key. Running Llama 3.1 (8B-Instruct) requires access to the model on Hugging Face.

## Usage

```bash
# Supervised models: fine-tuning on the experimental training subsets and evaluation on the test set
python 01-supervml_finetuning.py

# Generative LLMs: zero-shot and few-shot annotation of the test set
python 02-genllm_prediction.py
```

The training and validation subsets used in the three experiments are provided in `data/wip/`. They were generated with fixed random seeds, and each `_train.csv` file has a matching `_val.csv` file obtained with an 80:20 split. Using these files reproduces the experiments on exactly the same subsets reported in the paper.
