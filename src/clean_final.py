import json
import os
import ast

def clean_and_format_dataset(input_path, output_path):
    print(f"🧹 Cleaning dataset from: {input_path}")
    
    if not os.path.exists(input_path):
        print(f"❌ Error: The file '{input_path}' was not found.")
        return

    with open(input_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    cleaned_data = []
    
    for item in data:
        instruction = item.get("instruction", "")
        output = item.get("output", "")
        
  
        if isinstance(output, list):
            output = " ".join(output)
        elif isinstance(output, str) and output.startswith("[") and output.endswith("]"):
            try:
                parsed_list = ast.literal_eval(output)
                if isinstance(parsed_list, list):
                    output = ", ".join(parsed_list)
            except:
                pass 
        
        if instruction and output:
            cleaned_data.append({
                "instruction": instruction.strip(),
                "input": "",
                "output": str(output).strip()
            })


    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(cleaned_data, f, indent=4, ensure_ascii=False)
        
    print(f"✨ Done! Cleaned {len(data)} items -> Saved {len(cleaned_data)} items.")
    print(f"💾 READY FOR COLAB: {output_path}")

if __name__ == "__main__":
    
    clean_and_format_dataset("data/processed/train_full_v2.json", "data/processed/train_ready.json")