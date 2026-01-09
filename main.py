from src.ingestion import DataIngestion
from src.generation import DatasetGenerator
import json
import os
import time  # <-- Import time needed for sleep

def main():
    # 1. Initialize
    ingestor = DataIngestion()
    generator = DatasetGenerator(model_name="llama-3.3-70b-versatile")
    # 2. Define Sources
    url = "https://en.wikipedia.org/wiki/Charging_station"
    pdf_path = "data/raw/manual.pdf"
    
    full_text = ""

    # 3. Collect Data (Web)
    print("--- 🌐 Step 1: Web Scraping ---")
    web_text = ingestor.scrape_url(url)
    if web_text:
        full_text += web_text + " "

    # 4. Collect Data (PDF)
    print("\n--- 📄 Step 2: PDF Extraction ---")
    if os.path.exists(pdf_path):
        pdf_text = ingestor.load_pdf(pdf_path)
        if pdf_text:
            full_text += pdf_text
    else:
        print(f"⚠️ PDF file not found at {pdf_path}. Skipping.")

    print(f"\n📊 Total Data Collected: {len(full_text)} characters.")

    if len(full_text) < 100:
        print("❌ Not enough data to proceed.")
        return

    # 5. Chunking & Generation
    chunk_size = 2000
    chunks = [full_text[i:i+chunk_size] for i in range(0, len(full_text), chunk_size)]
    
    final_dataset = []
    
    # --- SAFETY LIMIT ---
    # Process only first 20 chunks to prevent Crashing/Overheating
    safe_limit = 20 
    chunks_to_process = chunks[:safe_limit]
    
    print(f"\n🚀 Starting Generation on {len(chunks_to_process)} chunks (Limited for stability)...")
    
    for i, chunk in enumerate(chunks_to_process): 
        print(f"--- Processing Chunk {i+1}/{len(chunks_to_process)} ---")
        try:
            qa_pairs = generator.generate_qa_pairs(chunk)
            if qa_pairs:
                final_dataset.extend(qa_pairs)
                print(f"   ✅ Success: {len(qa_pairs)} pairs generated.")
            else:
                print("   ⚠️ No pairs generated for this chunk.")
            
            # --- CRITICAL FIX: COOLDOWN ---
            print("   💤 Cooling down for 4 seconds...")
            time.sleep(4) 
            
        except Exception as e:
            print(f"   ❌ Error on chunk {i+1}: {e}")

    # 6. Save
    os.makedirs("data/processed", exist_ok=True)
    with open("data/processed/train_full_v2.json", "w", encoding="utf-8") as f:
        json.dump(final_dataset, f, indent=4, ensure_ascii=False)
    
    print(f"\n🎉 Done! Total QA Pairs: {len(final_dataset)}")

if __name__ == "__main__":
    main()