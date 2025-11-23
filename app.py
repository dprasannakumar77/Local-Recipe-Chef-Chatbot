# app.py - FINAL SUPER FAST VERSION (3-6 seconds per reply)
from fastapi import FastAPI
from pydantic import BaseModel
from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline

app = FastAPI()

# SUPER FAST MODEL (1.1B) - replies in 3-6 seconds on any laptop
model_name = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"

print("Loading TinyLlama (super fast model)... takes 30 seconds first time")

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    torch_dtype="auto",
    low_cpu_mem_usage=True
)

pipe = pipeline(
    "text-generation",
    model=model,
    tokenizer=tokenizer,
    max_new_tokens=250,
    temperature=0.7,
    do_sample=True,
    top_p=0.9
)

class Query(BaseModel):
    ingredients: str

@app.get("/")
def home():
    return {"status": "Recipe bot ready! Use the chat UI"}

@app.post("/recipe")
def get_recipe(q: Query):
    prompt = f"<|system|>\nYou are a friendly chef. Give one tasty recipe using only these ingredients: {q.ingredients}<|assistant|>\n"
    
    result = pipe(prompt)[0]["generated_text"]
    recipe = result.split("<|assistant|>")[-1].strip()
    
    return {"recipe": recipe}