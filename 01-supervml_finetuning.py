
import os
import pandas as pd
import numpy as np
from math import ceil
from datasets import Dataset
from transformers import (
    AutoTokenizer,
    DataCollatorWithPadding,
    AutoModelForSequenceClassification,
    TrainingArguments,
    Trainer
)
from transformers.trainer_callback import EarlyStoppingCallback
from huggingface_hub import login
import torch
from sklearn.metrics import classification_report
import shutil


# Configuration setup -----------------------------------------------------

# Initialize folder containing train/val splits
dataset_folder = "data/wip/harrison_datasets_train-diversity-groups"

# Define test set file
test_file = "data/input/harrison_test.csv"

# Define supervised HuggingFace model to fine-tune (allenai/longformer-base-4096, google/bigbird-roberta-base, google/bigbird-roberta-large)
model_name = "google/bigbird-roberta-base"

# HuggingFace Hub configuration (optional)
push_to_hub = False
hf_token = os.getenv("HF_TOKEN")
hf_username = os.getenv("HF_USERNAME")

# Define Training hyperparameters
batch_size = 2
gradient_accumulation_steps = 4
gradient_checkpointing = True
fp16 = True
epochs = 10
learning_rate = 2e-5
weight_decay = 0.01
early_stopping = True
early_stopping_patience = 10

# Define final test results file
output_file = "data/output/test_diversity-groups_results/harrison_test_diversity-groups_results_bigbird-base.xlsx"

# Specify a single data file split for training or None to train on all splits in the folder
single_split = None   # e.g., "split1_train.csv" or None for all the splits in the folder
custom_model_name = None  # Name to save the model if single_split is specified (e.g., "bert_patents_split1")

# Login to HuggingFace Hub (if enabled)
if push_to_hub:
    if not hf_token or not hf_username:
        raise ValueError(
            "HF_TOKEN and HF_USERNAME must be set to push models to Hugging Face."
        )
    login(token=hf_token)

# Initilize device (GPU if available, otherwise CPU)
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print("Using device:", device)

# Set the tokenizer
tokenizer = AutoTokenizer.from_pretrained(model_name)

# Dynamic padding during batching
data_collator = DataCollatorWithPadding(tokenizer=tokenizer)

# Define tokenization function
def tokenize_function(example):
    return tokenizer(example["text"], truncation=True, max_length=1024)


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
num_labels = len(id2label)
label_ids = sorted(id2label.keys())

# Convert test datataset into HuggingFace Dataset format
test_dataset = Dataset.from_pandas(test_df)

# Tokenize the entire test dataset
test_dataset = test_dataset.map(tokenize_function, batched=True)


# Training and evaluation loop -----------------------------------------------------

# List all files in the dataset folder
files = sorted(os.listdir(dataset_folder))

# Select training split files (single split or all splits in the folder)
if single_split is not None:
    train_files = [single_split]
else:
    train_files = [f for f in files if f.endswith("_train.csv")]

# Store results for all training runs of dataset splits
all_results = []

# Loop through each train/val split file to perform fine-tuning and test evaluation
for train_file in train_files:

    print(f"\nTraining model for split: {train_file}")

    # Corresponding validation file
    val_file = train_file.replace("_train.csv", "_val.csv")

    # Load train and validation data
    train_df = pd.read_csv(os.path.join(dataset_folder, train_file))
    val_df = pd.read_csv(os.path.join(dataset_folder, val_file))

    # Convert to HuggingFace Dataset format
    train_dataset = Dataset.from_pandas(train_df)
    val_dataset = Dataset.from_pandas(val_df)

    # Tokenize datasets
    train_dataset = train_dataset.map(tokenize_function, batched=True)
    val_dataset = val_dataset.map(tokenize_function, batched=True)

    # Initialize a fresh model for each split
    model = AutoModelForSequenceClassification.from_pretrained(
        model_name,
        num_labels=num_labels,
        id2label=id2label,
        label2id=label2id
    )

    model.to(device)

    # Evaluate every 10% of training data
    eval_steps = max(1, ceil(len(train_dataset) * 0.1 / batch_size))

    # Define the model name for this split
    split_label = custom_model_name if single_split is not None else train_file.replace("_train.csv", "")

    if push_to_hub:
        hub_repo_name = f"{hf_username}/{split_label}"

    # Define training arguments
    training_args = TrainingArguments(
        output_dir="temp_trainer",
        learning_rate=learning_rate,
        per_device_train_batch_size=batch_size,
        gradient_accumulation_steps=gradient_accumulation_steps,
        per_device_eval_batch_size=batch_size,
        num_train_epochs=epochs,
        weight_decay=weight_decay,
        fp16=fp16,
        evaluation_strategy="steps",
        eval_steps=eval_steps,
        save_safetensors=False,
        save_strategy="steps",
        save_steps=eval_steps,
        save_total_limit=2,
        logging_strategy="no",
        load_best_model_at_end=True,
        metric_for_best_model="eval_loss",
        greater_is_better=False,
        report_to=["none"],
        push_to_hub=False,
    )

    # Optional early stopping
    callbacks = []
    if early_stopping:
        callbacks.append(
            EarlyStoppingCallback(
                early_stopping_patience=early_stopping_patience
            )
        )

    # Initialize HuggingFace Trainer
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_dataset,
        eval_dataset=val_dataset,
        tokenizer=tokenizer,
        data_collator=data_collator,
        callbacks=callbacks
    )

    # Train the model
    trainer.train()

    # Save the model locally and optionally push to HuggingFace Hub
    if single_split is not None:
        model_save_path = os.path.join("models", split_label)

        # Save best model locally
        print(f"Best checkpoint: {trainer.state.best_model_checkpoint} (eval_loss: {trainer.state.best_metric})")
        trainer.save_model(model_save_path)
        tokenizer.save_pretrained(model_save_path)
        print(f"Model saved locally to {model_save_path}")

        # Optionally push best model to HuggingFace Hub
        if push_to_hub:
            trainer.push_to_hub(
                repo_id=hub_repo_name,
                token=hf_token
            )
            print(f"Model pushed to HuggingFace Hub: {hub_repo_name}")

    # Test evaluation for each dataset split -----------------------------------------------------

    # Generate predictions on the test set
    predictions = trainer.predict(test_dataset)
    preds = np.argmax(predictions.predictions, axis=-1)

    # Generate classification report (precision, recall, f1)
    report = classification_report(
        test_df["label"],
        preds,
        output_dict=True
    )

    # Calculate total dataset size (train + val) for current split
    dataset_size = len(train_df) + len(val_df)

    # Store results in a dictionary for current split
    row_result = {
        "model_split": train_file.replace(".csv", ""),
        "dataset_size": dataset_size
    }

    # Metrics for each label
    for label_id, label_name in id2label.items():

        label_str = str(label_id)

        # Add label-level metrics to the results dictionary
        row_result[f"precision_{label_name}"] = report[label_str]["precision"]
        row_result[f"recall_{label_name}"] = report[label_str]["recall"]
        row_result[f"f1_{label_name}"] = report[label_str]["f1-score"]

    # Add total metrics to the results dictionary
    row_result["precision"] = report["weighted avg"]["precision"]
    row_result["recall"] = report["weighted avg"]["recall"]
    row_result["f1"] = report["weighted avg"]["f1-score"]

    all_results.append(row_result)

    # Thorough GPU memory cleanup before next training run
    del trainer
    del model
    del train_dataset
    del val_dataset
    torch.cuda.empty_cache()
    torch.cuda.synchronize()

    # Remove temporary checkpoints
    if os.path.exists("temp_trainer"):
        shutil.rmtree("temp_trainer")

# Saving test results -----------------------------------------------------

# Convert results to DataFrame
results_df = pd.DataFrame(all_results)

# Save results to Excel file
results_df.to_excel(output_file, index=False)

