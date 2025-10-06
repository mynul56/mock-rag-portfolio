from transformers import T5ForConditionalGeneration, T5Tokenizer

# Load T5-small model for text generation (offline, free)
model_name = 't5-small'
tokenizer = T5Tokenizer.from_pretrained(model_name)
model = T5ForConditionalGeneration.from_pretrained(model_name)

def generate_answer(question: str, context: str, max_length: int = 150) -> str:
    prompt = f"answer the question based on context: {context} question: {question}"
    input_ids = tokenizer.encode(prompt, return_tensors='pt')
    output_ids = model.generate(input_ids, max_length=max_length)
    answer = tokenizer.decode(output_ids[0], skip_special_tokens=True)
    return answer