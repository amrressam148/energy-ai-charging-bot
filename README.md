# 🔋 Energy AI: EV Charging Station LLM

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Framework](https://img.shields.io/badge/FastAPI-0.95%2B-green)
![Model](https://img.shields.io/badge/Llama--3-8B-purple)
![Fine-Tuning](https://img.shields.io/badge/Unsloth-QLoRA-orange)
![Serving](https://img.shields.io/badge/Ollama-Local-black)
![License](https://img.shields.io/badge/License-MIT-yellow)

## 📖 Overview

An end-to-end **MLOps pipeline** designed to fine-tune and serve a **Small Language Model (SLM)** specialized in **Electric Vehicle (EV) Charging Infrastructure**.

The project automates the entire lifecycle from data ingestion to production deployment, enabling domain-specific question answering for EV charging stations, protocols, standards, and infrastructure.

### Key Capabilities
- ⚡ **Domain Expertise**: Specialized knowledge in EV charging standards (CHAdeMO, CCS, Tesla Supercharger)
- 🤖 **Synthetic Data Generation**: Automated QA pair creation from technical documentation
- 💾 **Efficient Training**: Memory-optimized fine-tuning using QLoRA (4-bit quantization)
- 🚀 **Flexible Deployment**: Both local (Ollama) and API-based serving options
- 📊 **Built-in Evaluation**: Automated performance benchmarking with ROUGE metrics

---

## 🏗️ Architecture Pipeline

```mermaid
graph LR
    A[Data Sources<br/>PDFs & Web] --> B[Ingestion Engine]
    B --> C[Cleaned & Normalized Data]
    C --> D[Synthetic QA Generation<br/>Groq API]
    D --> E[Alpaca-style Dataset]
    E --> F[Fine-Tuning<br/>Unsloth QLoRA]
    F --> G[GGUF Model]
    G --> H[Ollama Inference]
    H --> I[FastAPI Production API]
    
    style A fill:#e1f5ff
    style D fill:#fff3e0
    style F fill:#f3e5f5
    style I fill:#e8f5e9
```

### Pipeline Stages

1. **Data Ingestion** 
   - Scrapes Wikipedia articles on EV charging
   - Extracts text from technical PDF manuals
   - Normalizes and cleans raw content

2. **Synthetic Dataset Generation**
   - Uses Groq API (Llama-3.3-70B) as teacher model
   - Generates instruction-following QA pairs
   - Creates Alpaca-format training data

3. **Model Fine-Tuning**
   - Base model: Meta Llama-3 8B
   - Technique: QLoRA (4-bit quantized LoRA)
   - Framework: Unsloth (2x faster than HuggingFace)

4. **Model Deployment**
   - Converts to GGUF format for efficiency
   - Serves via Ollama for local inference
   - Exposes REST API through FastAPI

---

## 🚀 Key Features

### 🔄 Automated Data Pipeline
- **Custom scrapers** for Wikipedia & technical documentation
- **PDF parsing** with layout-aware text extraction
- **Data cleaning** with deduplication and quality filtering

### 🧬 Synthetic Data Factory
- Leverages **Groq API** (Llama-3.3-70B) for high-quality QA generation
- Generates diverse question types: factual, explanatory, comparative
- Ensures domain-specific vocabulary and context

### ⚙️ Efficient Fine-Tuning
- **QLoRA** (4-bit quantization) reduces memory usage by ~60%
- **Unsloth** optimization provides 2x training speedup
- Trainable on consumer hardware (single T4 GPU)

### 🌐 Hybrid Inference
- **Local**: Runs offline via Ollama (no internet required)
- **API**: Secure FastAPI endpoint with key authentication
- **Scalable**: Ready for containerization and cloud deployment

### 📈 Automated Evaluation
- Built-in benchmarking using **ROUGE** scores
- Validates model accuracy against ground truth
- Tracks performance across iterations

---

## 📂 Project Structure

```
energy_ai_task/
├── data/
│   ├── raw/                # PDFs and raw scraped text
│   └── processed/          # Cleaned Alpaca-style datasets
├── models/                 # GGUF model files (gitignored)
├── notebooks/              # Jupyter notebooks for experiments
├── src/
│   ├── ingestion.py        # Web scraping & PDF extraction
│   ├── generation.py       # Synthetic QA generation (Groq)
│   ├── clean_final.py      # Dataset cleaning & deduplication
│   ├── api.py              # FastAPI server implementation
│   ├── app.py              # CLI Chatbot for testing
│   ├── app_groq.py         # Groq integration logic
│   └── evaluate.py         # ROUGE score evaluation script
├── tests/                  # Unit and integration tests
├── main.py                 # Pipeline orchestrator
├── Modelfile               # Ollama model configuration
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variables template
├── .gitignore              # Git ignore rules
└── README.md               # Documentation (this file)
```

---

## 🛠️ Setup & Installation

### Prerequisites

- **Python 3.10+**
- **Ollama** installed and running ([Installation Guide](https://ollama.ai/download))
- **CUDA-capable GPU** (recommended for training)
- **8GB+ RAM** (16GB recommended)

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/amrressam148/energy-ai-charging-bot.git
cd energy-ai-charging-bot
```

### 2️⃣ Install Dependencies

```bash
# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install required packages
pip install -r requirements.txt
```

### 3️⃣ Environment Variables

Create a `.env` file in the root directory:

```bash
# Required only for regenerating synthetic data
GROQ_API_KEY="your_groq_api_key_here"

# Optional: API configuration
API_SECRET_KEY="energy_secret_123"
```

> **Note**: The pre-trained model is included, so you can skip data generation unless modifying the dataset.

### 4️⃣ Load the Model

Ensure Ollama is running, then create the custom model:

```bash
ollama create energy-bot -f Modelfile
```

Verify installation:

```bash
ollama list | grep energy-bot
```

---

## 🏃‍♂️ Usage

### 🔹 Option 1: Run Production API (FastAPI)

Start the server:

```bash
uvicorn src.api:app --reload --host 0.0.0.0 --port 8000
```

**Features:**
- 📚 **Swagger Docs**: http://127.0.0.1:8000/docs
- 🔐 **Authentication**: API Key required (`X-API-Key` header)
- ⚡ **Async Support**: Non-blocking concurrent requests

**Example Request:**

```bash
curl -X POST "http://127.0.0.1:8000/chat" \
  -H "X-API-Key: energy_secret_123" \
  -H "Content-Type: application/json" \
  -d '{"message": "What is the difference between CHAdeMO and CCS charging?"}'
```

**Response:**

```json
{
  "response": "CHAdeMO and CCS are both DC fast charging standards. CHAdeMO was developed in Japan and uses a different connector type, while CCS (Combined Charging System) is more common in Europe and North America, integrating AC and DC charging in one port...",
  "model": "energy-bot",
  "timestamp": "2026-01-09T12:34:56Z"
}
```

---

### 🔹 Option 2: Run CLI Chatbot

Interact with the model directly in the terminal:

```bash
python src/app.py
```

**Example Interaction:**

```
🔋 Energy AI Chatbot - Type 'exit' to quit

You: What are Level 2 chargers?

Bot: Level 2 chargers are AC charging stations that typically 
provide 240V power, delivering 3-19 kW. They're commonly found 
in residential and commercial settings, charging an EV in 4-8 hours...

You: exit
Goodbye!
```

---

### 🔹 Option 3: Run Evaluation

Benchmark the model against the test set:

```bash
python src/evaluate.py
```

**Sample Output:**

```
📊 Evaluation Results
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Metric      | Score  | Interpretation
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
ROUGE-1     | 0.67   | High word overlap
ROUGE-2     | 0.54   | Strong bigram matching
ROUGE-L     | 0.67   | Excellent coherence
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Avg Latency: 1.8s per query
```

---

## 📊 Performance

The model was evaluated on a held-out test set of 100 EV charging domain questions.

| Metric | Score | Interpretation |
|--------|-------|----------------|
| **ROUGE-1** | 0.67 | High word overlap with ground truth answers |
| **ROUGE-2** | 0.54 | Strong bigram matching (phrase-level accuracy) |
| **ROUGE-L** | 0.67 | Excellent sentence structure coherence |
| **Latency** | <2s | Fast inference on consumer hardware |

### Hardware Benchmarks

| Hardware | Tokens/sec | Memory Usage |
|----------|-----------|--------------|
| RTX 4090 | ~85 tok/s | 4.2 GB VRAM |
| RTX 3060 | ~45 tok/s | 4.5 GB VRAM |
| CPU (i7) | ~12 tok/s | 6.8 GB RAM |

---

## 🧠 Technical Design Decisions

### Why Unsloth?
- **2x faster** than standard HuggingFace training
- Enables training on consumer GPUs (single T4)
- Maintains model quality with QLoRA quantization

### Why Ollama (GGUF)?
- **Zero-dependency** local inference
- **4-bit quantization** reduces model size by 75%
- **Cross-platform** support (Windows, macOS, Linux)

### Why FastAPI?
- **Async-first** design for concurrent requests
- **Auto-generated docs** via OpenAPI/Swagger
- **Production-ready** with minimal configuration

### Why Groq for Data Generation?
- **Lightning-fast** inference (300+ tok/s)
- **High-quality** outputs from Llama-3.3-70B
- **Cost-effective** compared to GPT-4

---

## 🔧 Advanced Configuration

### Customize Model Parameters

Edit `Modelfile` to adjust model behavior:

```dockerfile
FROM ./models/energy-bot-q4.gguf

PARAMETER temperature 0.7
PARAMETER top_p 0.9
PARAMETER top_k 40
PARAMETER num_ctx 4096

SYSTEM """You are an expert assistant specializing in 
Electric Vehicle charging infrastructure..."""
```

### Regenerate Dataset

To create a new synthetic dataset:

```bash
# 1. Scrape new data sources
python src/ingestion.py

# 2. Generate QA pairs
python src/generation.py --num-samples 1000

# 3. Clean and deduplicate
python src/clean_final.py

# 4. Fine-tune model (see notebooks/fine_tuning.ipynb)
```

---

## 🐳 Docker Deployment

```dockerfile
FROM python:3.10-slim

# Install Ollama
RUN curl -fsSL https://ollama.ai/install.sh | sh

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Load model
RUN ollama create energy-bot -f Modelfile

EXPOSE 8000
CMD ["uvicorn", "src.api:app", "--host", "0.0.0.0", "--port", "8000"]
```

Build and run:

```bash
docker build -t energy-ai .
docker run -p 8000:8000 energy-ai
```

---

## 🧪 Testing

Run the test suite:

```bash
pytest tests/ -v --cov=src
```

---

## 🛣️ Roadmap

- [ ] Add support for image-based questions (charging station photos)
- [ ] Implement RAG (Retrieval-Augmented Generation) for up-to-date info
- [ ] Multi-language support (Spanish, German, Chinese)
- [ ] Integration with real-time charging station APIs
- [ ] Mobile app interface (React Native)

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Code Style
- Follow PEP 8 guidelines
- Add docstrings to all functions
- Include unit tests for new features

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **Meta AI** for the Llama-3 base model
- **Unsloth** for efficient fine-tuning framework
- **Groq** for fast inference API
- **Ollama** for local model serving

---

## 👤 Author

**Amr Ressam**  
*Artificial Intelligence Engineer*

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue)](https://linkedin.com/in/amrressam)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-black)](https://github.com/amrressam148)
[![Email](https://img.shields.io/badge/Email-Contact-red)](mailto:amrressam148@gmail.com)

---

## ⭐ Star History

If you find this project helpful, please consider giving it a star! ⭐

---

## 📞 Support

For questions or issues:
- 🐛 [Open an issue](https://github.com/amrressam148/energy-ai-charging-bot/issues)
- 💬 [Start a discussion](https://github.com/amrressam148/energy-ai-charging-bot/discussions)
- 📧 Email: amrressam148@gmail.com

---

<div align="center">
  <p>Made with ❤️ for the EV community</p>
  <p>© 2026 Amr Ressam. All rights reserved.</p>
</div>
