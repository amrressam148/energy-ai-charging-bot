import json
import random
import ollama
from rouge_score import rouge_scorer
import statistics

def evaluate_model():
    print("📊 Starting Model Evaluation (ROUGE Score)...")
    print("---------------------------------------------")

    # 1. Load the dataset
    data_path = "data/processed/train_ready.json"
    try:
        with open(data_path, "r", encoding="utf-8") as f:
            dataset = json.load(f)
    except FileNotFoundError:
        print("❌ Error: Dataset not found.")
        return

    # Take a random sample (e.g., 5 questions) to save time
    sample_size = 5
    test_samples = random.sample(dataset, min(sample_size, len(dataset)))
    
    # 2. Initialize the ROUGE scorer
    scorer = rouge_scorer.RougeScorer(
        ['rouge1', 'rougeL'],
        use_stemmer=True
    )
    
    scores_rouge1 = []
    scores_rougeL = []

    print(f"🧪 Testing on {len(test_samples)} random samples...\n")

    for i, item in enumerate(test_samples):
        question = item['instruction']
        reference_answer = item['output']
        
        # Prepare the prompt in the same instruction format used during training
        prompt = f"""
Below is an instruction that describes a task, paired with an input that provides further context.
Write a response that appropriately completes the request.

### Instruction:
{question}

### Response:
"""
        
        # Run inference using the fine-tuned model
        response = ollama.generate(
            model="energy-bot",
            prompt=prompt,
            options={
                "temperature": 0.1,  # Low temperature for deterministic output
                "stop": ["### Instruction", "### Request"]  # Stop tokens
            }
        )
        model_answer = response['response'].strip()

        # Compute ROUGE scores
        scores = scorer.score(reference_answer, model_answer)
        r1 = scores['rouge1'].fmeasure
        rl = scores['rougeL'].fmeasure
        
        scores_rouge1.append(r1)
        scores_rougeL.append(rl)

        # Display sample results
        print(f"📝 Sample {i + 1}:")
        print(f"   Q: {question[:50]}...")
        print(f"   ✅ Reference: {reference_answer[:50]}...")
        print(f"   🤖 Model: {model_answer[:50]}...")
        print(f"   📈 ROUGE-L: {rl:.4f}\n")

    # 3. Final aggregated results
    avg_r1 = statistics.mean(scores_rouge1)
    avg_rl = statistics.mean(scores_rougeL)

    print("---------------------------------------------")
    print("🏆 FINAL EVALUATION RESULTS:")
    print(f"   🔵 Average ROUGE-1: {avg_r1:.4f} (Word Overlap)")
    print(f"   🟢 Average ROUGE-L: {avg_rl:.4f} (Sentence Structure)")
    print("---------------------------------------------")
    
    # Simple qualitative evaluation based on ROUGE-L
    if avg_rl > 0.5:
        print("🎉 Conclusion: Model performance is EXCELLENT!")
    elif avg_rl > 0.3:
        print("✅ Conclusion: Model performance is GOOD.")
    else:
        print("⚠️ Conclusion: Model needs more training.")

# Entry point
if __name__ == "__main__":
    evaluate_model()
