# Supervised Machine Learning or Generative LLMs? Data Annotation in Innovation and Technology Management Research

Data, code and results for the paper *Supervised Machine Learning or Generative LLMs? Data Annotation in Innovation and Technology Management Research*.

## Overview

Large Language Models (LLMs) are increasingly used in Innovation and Technology Management research to annotate textual data and operationalise theoretical constructs. This repository contains the data and code used to compare **fine-tuned supervised models** with **generative LLMs** (seven prompting strategies) on four theory-driven annotation tasks, and to test how the quantity, textual diversity and class balance of the annotated training data affect the performance of supervised models relative to generative LLMs.

The study addresses the following research question:

> **RQ.** Under which training data conditions, in terms of quantity, textual diversity, and class balance, do supervised machine learning models outperform generative LLMs in theory-driven data annotation?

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
| Generative LLMs | Zero-shot, few-shot, chain-of-thought (CoT), role-based, self-consistency, tree-of-thought (ToT) and reflection on search trees (RoT) prompting | GPT-4o, GPT-4o mini, Llama 3.1 (8B-Instruct) |

## Experiments

1. **Baseline**: supervised models fine-tuned on the full training set vs. the 21 generative configurations (3 LLMs × 7 prompting strategies).
2. **Data quantity**: training subsets from 10% to 100% of the training set (step 10%), 10 random samples each.
3. **Data diversity**: 10 overlapping windows of 500 observations along the TF-IDF cosine-dissimilarity distribution, 10 random samples each.
4. **Class balance**: 9 class ratios from 10:90 to 90:10 at fixed training size, 10 random samples each.

All models are evaluated on the same held-out test set using weighted precision, recall and F1-score.

## Repository structure

```
.
├── 01-supervml_finetuning.py     # Fine-tuning and evaluation of the supervised models
├── 02-genllm_prediction.py       # Annotation with generative LLMs (seven prompting strategies)
├── prompts.py                    # Prompts used for each dataset and strategy (also in Appendix A of the paper)
├── requirements.txt
└── data
    ├── input                     # Train/test splits of the four datasets
    ├── wip                       # Training/validation subsets used in the three experiments
    │   ├── <dataset>_datasets_train-quantity          # e.g. carlson_010_01_train.csv (10% of training set, sample 01)
    │   ├── <dataset>_datasets_train-diversity-groups  # e.g. carlson_w01_01_train.csv (window 1, sample 01)
    │   └── <dataset>_datasets_train-classratio        # e.g. carlson_class1-10_class0-90_01_train.csv (10:90, sample 01)
    └── output
        ├── performance_summary_table.xlsx  # Baseline: all supervised and generative configurations (Table 3)
        ├── quantity_graph.png              # Experiment 1: data quantity (Figure 1)
        ├── div_groups_graph.png            # Experiment 2: data diversity (Figure 2)
        └── classratio_graph.png            # Experiment 3: class balance (Figure 3)
```

The files in `data/output/` are the results reported in the paper. The summary table contains weighted precision, recall and F1-score for each model and dataset. In the figures, boxplots show the F1-score of the supervised models across the 10 random samples, and the dashed line marks the best generative configuration for each dataset.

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

The scripts are not meant to be run as they are: each one handles one configuration at a time and must first be adapted in the configuration section at the top of the file.

- `01-supervml_finetuning.py` fine-tunes a supervised model on the training subsets of one experiment and evaluates it on the test set. Set the folder with the training subsets, the test set, the model, the hyperparameters and the output file.
- `02-genllm_prediction.py` annotates the test set of one dataset with the generative LLMs. Set the test set, the prompts of the corresponding dataset (from `prompts.py`), the models, the OpenAI API key and Hugging Face token, and the output file.

The output folder must exist before running the scripts.

The training and validation subsets used in the three experiments are provided in `data/wip/`. They were generated with fixed random seeds, and each `_train.csv` file has a matching `_val.csv` file obtained with an 80:20 split. Using these files reproduces the experiments on exactly the same subsets reported in the paper.
