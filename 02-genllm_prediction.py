import os
import pandas as pd
import numpy as np
from tqdm import tqdm
from sklearn.metrics import classification_report
from openai import OpenAI
import os
from huggingface_hub import login
from transformers import pipeline
import torch

from prompts import miric_zero_shot, miric_few_shot, miric_cot, miric_rule_based, miric_self_consistency, miric_tot, miric_rot, carlson_zero_shot, carlson_few_shot, carlson_cot, carlson_rule_based, carlson_self_consistency, carlson_tot, carlson_rot, harrison_zero_shot, harrison_few_shot, harrison_cot, harrison_rule_based, harrison_self_consistency, harrison_tot, harrison_rot, masclans_zero_shot, masclans_few_shot, masclans_cot, masclans_rule_based, masclans_self_consistency, masclans_tot, masclans_rot

# Configuration setup -----------------------------------------------------

# Define test set file
test_file = "data/input/masclans_test.csv"

# Define final test results file
output_file = "data/output/test_genllm_results/masclans_genllm_test_zf-results.xlsx"

# Set models ("gpt-4o", "gpt-4o-mini", "meta-llama/Llama-3.1-8B-Instruct")
models = ["gpt-4o", "gpt-4o-mini", "meta-llama/Llama-3.1-8B-Instruct"]

# Define prompting strategies ("zero_shot", "few_shot", "cot", "rule_based", "self_consistency", "tot", "rot")
prompting_strategies = {"zero_shot": masclans_zero_shot, "few_shot": masclans_few_shot}

# Set OpenAI API key (Vito)
openai_api_key = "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"

# OpenAI client
client = OpenAI(api_key=openai_api_key)

# Login to HuggingFace Hub
hf_token = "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"
login(token=hf_token)

# HuggingFace LLaMA pipeline
llama_pipe = pipeline(
    "text-generation",
    model="meta-llama/Llama-3.1-8B-Instruct",
    token=hf_token,
    device_map="auto",
    torch_dtype=torch.float16
)

# Test dataset preparation -----------------------------------------------------

# Import test dataset
test_df = pd.read_csv(test_file)

# Extract unique (label_id, text_label) pairs
unique_labels = (
    test_df[["label", "text_label"]]
    .drop_duplicates()
    .sort_values("label")
)

# Build id2label and label2id dictionaries
id2label = dict(zip(unique_labels["label"], unique_labels["text_label"]))
label2id = dict(zip(unique_labels["text_label"], unique_labels["label"]))
label_list = list(id2label.values())


# Prompting call definition -----------------------------------------------------

# Create a function to classify text using the LLM specified and prompt template
def classify_text(text, model, prompt_template):

    prompt = prompt_template.format(text=text)

    # OpenAI GPT family
    if model.startswith("gpt"):
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0,
            max_tokens=3
        )
        answer = response.choices[0].message.content.strip()

    # LLaMA family
    elif "meta-llama/Llama-3.1-8B-Instruct" in model:
        output = llama_pipe(prompt, max_new_tokens=3, do_sample=False)[0]["generated_text"]
        answer = output[len(prompt):].strip() 

    # Unknown model
    else:
        raise ValueError(f"Model '{model}' not supported in classify_text function.")

    # Convert output to 1/0
    for char in answer:
        if char == "1":
            return 1
        elif char == "0":
            return 0
    return 0  # fallback

# Prompting prediction and test evaluation -----------------------------------------------------

# Initialize a list to store results for all model + prompt strategy combinations
all_results = []

# Iterate over each model defined in the `models` list and each prompting strategy defined in the `prompting_strategies` list
for model in models:
    for strategy_name, strategy in prompting_strategies.items():
        
        # Print status to track which model and strategy are currently running
        print(f"\nRunning model: {model} | strategy snippet: {strategy_name}...")

        # Initialize a list to store predictions for the current model + strategy
        predictions = []

        # Loop through each text in the test dataset and classify it using the current model and prompting strategy
        for text in tqdm(test_df["text"].tolist()):
            pred_label = classify_text(text, model, strategy)
            predictions.append(pred_label)

        # Compute metrics
        report = classification_report(
            test_df["label"],
            predictions,
            output_dict=True,
            zero_division=0
        )
        
        # Create a dictionary to store results for this model + prompt combination
        row_result = {
            "model": model,
            "prompt_strategy": strategy_name
        }

        # Add class-level metrics
        for label_id, label_name in id2label.items():

            label_str = str(label_id)
            
            row_result[f"precision_{label_name}"] = report[label_str]["precision"]
            row_result[f"recall_{label_name}"] = report[label_str]["recall"]
            row_result[f"f1_{label_name}"] = report[label_str]["f1-score"]

        # Add total metrics to the results dictionary
        row_result["precision"] = report["weighted avg"]["precision"]
        row_result["recall"] = report["weighted avg"]["recall"]
        row_result["f1"] = report["weighted avg"]["f1-score"]

        all_results.append(row_result)

# Data saving -----------------------------------------------------

# Convert results to DataFrame
results_df = pd.DataFrame(all_results)

# Save results to Excel file
results_df.to_excel(output_file, index=False)
