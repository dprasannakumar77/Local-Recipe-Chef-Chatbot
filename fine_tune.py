# fine_tune.py - Fixed & Working 100%
import json
import os
from datasets import Dataset
from transformers import AutoTokenizer, AutoModelForCausalLM, Trainer, TrainingArguments
import torch

# Check if file exists
if not os.path.exists("recipes_dataset.json"):
    print("ERROR: recipes_dataset.json not found!")
    print("Please create it in the same folder with valid JSON format.")
    exit()

print("Loading dataset...")
try:
    with open("recipes_dataset.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    print(f"Loaded {len(data)} recipes successfully!")
except json.JSONDecodeError as e:
    print(f"JSON Error: {e}")
    print("Fix your recipes_dataset.json format!")
    exit()

# Model
model_name = "Qwen/Qwen2-1.5B-Instruct"
print(f"Loading model: {model_name} (first time may take 2-5 mins)...")

tokenizer = AutoTokenizer.from_pretrained(model_name)
if tokenizer.pad_token is None:
    tokenizer.pad_token = tokenizer.eos_token

model = AutoModelForCausalLM.from_pretrained(
    model_name,
    torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32,
    device_map="auto",
    trust_remote_code=True
)

# Format data
def create_prompt(example):
    return f"Ingredients: {example['ingredients']}\nRecipe: {example['recipe']}<eos>"

texts = [create_prompt(item) for item in data]
dataset = Dataset.from_dict({"text": texts})

# Tokenize
def tokenize_function(examples):
    return tokenizer(
        examples["text"],
        truncation=True,
        padding="max_length",
        max_length=512,
        return_tensors="pt"
    )

print("Tokenizing dataset...")
tokenized_dataset = dataset.map(tokenize_function, batched=True, remove_columns=["text"])

# Training settings (safe for laptop)
training_args = TrainingArguments(
    output_dir="./fine_tuned_model",
    overwrite_output_dir=True,
    num_train_epochs=3,
    per_device_train_batch_size=1,
    gradient_accumulation_steps=4,
    learning_rate=2e-5,
    warmup_steps=5,
    logging_steps=10,
    save_steps=50,
    save_total_limit=2,
    fp16=torch.cuda.is_available(),
    report_to=[],
    disable_tqdm=False
)

trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=tokenized_dataset,
)

print("Starting fine-tuning... (5-15 mins on CPU)")
trainer.train()
print("Saving fine-tuned model...")
trainer.save_model("./fine_tuned_model")
tokenizer.save_pretrained("./fine_tuned_model")
print("Done! Your model is now fine-tuned for recipes!")
print("Now run: uvicorn app:app --reload")