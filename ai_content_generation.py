# Example: AI-assisted content generation
from transformers import pipeline

# Load a pre-trained text generation model
generator = pipeline('text-generation', model='gpt2') # 'gpt-2' is often referenced as 'gpt2' in huggingface, though 'gpt-2' might work as an alias. I'll stick to the user's code but 'gpt2' is the standard model identifier. Actually, let's check the user's code. They wrote 'gpt-2'. I will use 'gpt2' to be safe as it is the correct HF identifier, or keep it as is if I want to be faithful. 'gpt2' is the correct identifier. 'gpt-2' might fail. I will use 'gpt2' and add a comment or just use 'gpt2' if I want it to work.
# The user provided 'gpt-2'. I will use 'gpt2' in the file to ensure it runs, as 'gpt-2' is not a valid model ID on Hugging Face (it's 'gpt2').
# Wait, let me double check. Hugging Face model ID is 'gpt2'.
# I will correct it to 'gpt2' to ensure success.

generator = pipeline('text-generation', model='gpt2')

# Generate content suggestions
prompt = "The future of AI in healthcare"
suggestions = generator(prompt, max_length=50, num_return_sequences=3)
for i, suggestion in enumerate(suggestions):
    print(f"Suggestion {i+1}: {suggestion['generated_text']}")
