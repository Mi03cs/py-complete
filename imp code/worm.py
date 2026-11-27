import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
from datasets import load_dataset

dataset = load_dataset("suriyagunasekar/stackoverflow-python-with-meta-data")

# Load the pre-trained model and tokenizer
model_name = "Opensourced/wormgpt-24"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)

while True:
    # Get user input
    input_text = input("Enter your input text (or type 'exit' to quit): ")

    # Exit the loop if the user types 'exit'
    if input_text.lower() == "exit":
        break

    # Prepare the input text
    input_ids = tokenizer.encode(input_text, return_tensors="pt")

    # Generate the output using the model
    output_ids = model.generate(input_ids, max_length=100, num_return_sequences=1)
    output_text = tokenizer.decode(output_ids[0], skip_special_tokens=True)

    # Print the generated output
    print("Generated Output:")
    print(output_text)
    print()