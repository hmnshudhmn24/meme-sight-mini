
# Meme Sight Mini

A lightweight **Moondream2-based vision-language model** designed to explain internet memes by breaking down their **visual cues, cultural context, references, and punchlines** in plain English.

---

## ✨ Overview

**Meme Sight Mini** helps users understand why a meme is funny (or at least why people *think* it is).  
Given a meme image, the model analyzes both the visual content and common internet culture patterns to produce a clear explanation.

This project is ideal for:
- Meme explanation tools
- Vision-language research
- Internet culture analysis
- Accessibility and content understanding

---

## 🚀 Features

- Explains meme images in plain English
- Understands visual layouts and text overlays
- Recognizes common meme templates
- Lightweight and efficient (Moondream2)
- Vision + language pipeline
- Hugging Face compatible
- Code-only, reproducible setup

---

## 🧠 Base Model

- **Moondream2** (Vision-Language Model)

---

## 📁 Project Structure

```
meme-sight-mini/
├── data/
│   └── meme_explanations.jsonl
├── training/
│   └── finetune_adapter.py
├── inference/
│   └── explain_meme.py
├── eval/
│   └── eval_explanations.py
├── scripts/
│   └── prepare_repo.py
├── requirements.txt
├── .gitattributes
├── LICENSE
└── README.md
```

---

## 🛠️ Requirements

- Python 3.9+
- CUDA-enabled GPU (recommended)
- PIL / Pillow for image handling
- Access to Moondream2 base model

```bash
pip install -r requirements.txt
```

---

## 📚 Dataset

Training data is stored in:

```
data/meme_explanations.jsonl
```

Format:
```json
{
  "image": "drake_hotline_bling.jpg",
  "instruction": "Explain this meme",
  "response": "This meme uses Drake from the Hotline Bling video to show rejection versus approval."
}
```

Images are referenced by filename and should be stored separately during training.

---

## 🏋️ Training (Adapter Fine-Tuning)

```bash
python training/finetune_adapter.py
```

---

## 🧪 Inference

```bash
python inference/explain_meme.py
```

---

## 🧪 Evaluation

```bash
python eval/eval_explanations.py
```

---

## ⚠️ Important Notes

- This repository contains **code only**
- Model weights are **not included**
- Upload trained weights to **Hugging Face**, not GitHub
- Use **Git LFS** for large files if needed

---

## 🎯 Use Cases

- Meme explanation apps
- Internet culture research
- Accessibility tools
- Educational content
- Vision-language experimentation

---

## 📜 License

Apache License 2.0

---

**Helping memes make sense — one image at a time.**
