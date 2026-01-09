# 🔋 Energy AI: EV Charging Station LLM

An end-to-end pipeline for fine-tuning and serving a Small Language Model (SLM) specialized in Electric Vehicle (EV) charging infrastructure.

## 🚀 Features
- **Automated Data Pipeline:** Scrapes web data and extracts PDF manuals (Wikipedia + Tesla Manuals).
- **Fine-Tuned Model:** Llama-3 (8B) optimized using Unsloth (LoRA/QLoRA) for memory efficiency.
- **Local Deployment:** Runs locally using Ollama (GGUF format).
- **Production API:** FastAPI endpoint with API Key authentication.
- **Evaluation:** Automated ROUGE score benchmarking.

## 📂 Project Structure
```bash
energy_ai_task/
├── data/               # Raw and processed datasets
├── models/             # GGUF model files
├── src/
│   ├── ingestion.py    # Web & PDF scraping
│   ├── generation.py   # Synthetic dataset generation (Groq/Ollama)
│   ├── api.py          # FastAPI server
│   ├── app.py          # CLI Chatbot
│   └── evaluate.py     # ROUGE evaluation script
├── main.py             # Pipeline orchestrator
└── README.md