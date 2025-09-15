import os
from datasets import load_dataset

# Define paths
RAW_DATA_DIR = os.path.join("data", "raw")
os.makedirs(RAW_DATA_DIR, exist_ok=True)

# Load dataset from Hugging Face
dataset = load_dataset("FremyCompany/AGCT-Dataset")

# Save train split as CSV
train_path = os.path.join(RAW_DATA_DIR, "agct_train.csv")
dataset["train"].to_csv(train_path, index=False)

print(f"Dataset saved at: {train_path}")

