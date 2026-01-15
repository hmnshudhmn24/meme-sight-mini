
from transformers import AutoProcessor, AutoModelForCausalLM
from PIL import Image
import torch

model_id = "hmnshudhmn24/meme-sight-mini"

processor = AutoProcessor.from_pretrained(model_id, trust_remote_code=True)
model = AutoModelForCausalLM.from_pretrained(
    model_id,
    device_map="auto",
    torch_dtype=torch.float16,
    trust_remote_code=True
)

image = Image.open("meme.jpg").convert("RGB")
prompt = "Explain this meme."

inputs = processor(images=image, text=prompt, return_tensors="pt").to(model.device)
output = model.generate(**inputs, max_new_tokens=150)

print(processor.decode(output[0], skip_special_tokens=True))
