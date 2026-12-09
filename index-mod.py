import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

model_name = "Qwen/Qwen2.5-0.5B-Instruct"

# Define a permanent cache folder inside your Google Drive
cache_directory = "/content/drive/MyDrive/huggingface_cache"

# Force redownloading to repair the corrupted files in the Google Drive cache
tokenizer = AutoTokenizer.from_pretrained(model_name, cache_dir=cache_directory, force_download=True)
device = "cuda" if torch.cuda.is_available() else "cpu"

model = AutoModelForCausalLM.from_pretrained(
    model_name,
    torch_dtype="auto",
    device_map="auto",
    cache_dir=cache_directory,
    # force_download=True # to download for the first time and then to rely on Drive to save it
)

# Prepare the prompt
messages = [
    {"role": "user", "content": "The capital of France is"}
]
text = tokenizer.apply_chat_template(
    messages,
    tokenize=False,
    add_generation_prompt=True
)

model_inputs = tokenizer([text], return_tensors="pt").to(device)

# Generate a response locally
generated_ids = model.generate(
    **model_inputs,
    max_new_tokens=512
)
generated_ids = [
    output_ids[len(input_ids):] for input_ids, output_ids in zip(model_inputs.input_ids, generated_ids)
]

response = tokenizer.batch_decode(generated_ids, skip_special_tokens=True)[0]
print(response)