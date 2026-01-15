
from datasets import load_dataset
from transformers import AutoProcessor, AutoModelForCausalLM, TrainingArguments
from peft import LoraConfig, get_peft_model
from trl import SFTTrainer

MODEL_ID = "vikhyatk/moondream2"

processor = AutoProcessor.from_pretrained(MODEL_ID)
model = AutoModelForCausalLM.from_pretrained(
    MODEL_ID,
    device_map="auto",
    torch_dtype="auto",
    trust_remote_code=True
)

lora = LoraConfig(r=8, lora_alpha=16, lora_dropout=0.05, task_type="CAUSAL_LM")
model = get_peft_model(model, lora)

dataset = load_dataset("json", data_files="data/meme_explanations.jsonl")

args = TrainingArguments(
    output_dir="./meme-sight-adapter",
    per_device_train_batch_size=1,
    gradient_accumulation_steps=4,
    num_train_epochs=3,
    learning_rate=2e-4,
    fp16=True
)

trainer = SFTTrainer(
    model=model,
    tokenizer=processor.tokenizer,
    train_dataset=dataset["train"],
    formatting_func=lambda x: f"<image>\nUser: {x['instruction']}\nAssistant: {x['response']}",
    args=args
)

trainer.train()
model.save_pretrained("meme-sight-mini")
