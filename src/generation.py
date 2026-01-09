import os
import json
from groq import Groq

class DatasetGenerator:
    def __init__(self, model_name="llama3-8b-8192"):
        # ---------------------------------------------------------
        api_key = os.getenv("GROQ_API_KEY") 
        if not api_key:
            raise ValueError("❌ Error: GROQ_API_KEY environment variable is not set.")
        # ---------------------------------------------------------
        
        self.client = Groq(api_key=self.api_key)
        self.model_name = model_name
        print(f"☁️ Generator initialized using Groq Cloud API: {self.model_name}")

    def generate_qa_pairs(self, text_chunk):
        """
        Generates synthetic Q&A pairs using Groq Cloud API.
        Extremely fast and reliable compared to local execution.
        """
        # print("☁️ Sending chunk to Groq Cloud...") # Uncomment if you want details
        
        prompt = f"""
        You are an expert AI creating a training dataset for an Electric Vehicle chatbot.
        Analyze the provided text and generate 3 high-quality Question-Answer pairs.
        
        CRITICAL RULES:
        1. Output MUST be a raw JSON list.
        2. Use EXACTLY these keys: "instruction", "input", "output".
        3. Do NOT include markdown formatting like ```json ... ```. Just the raw list.
        4. "input" should be an empty string "".

        Target Schema:
        [
            {{
                "instruction": "Question?",
                "input": "",
                "output": "Answer."
            }}
        ]

        Text to analyze:
        {text_chunk}
        """

        try:
            chat_completion = self.client.chat.completions.create(
                messages=[
                    {
                        "role": "user",
                        "content": prompt,
                    }
                ],
                model=self.model_name,
                temperature=0.5,
            )

            # Get the content
            content = chat_completion.choices[0].message.content
            
            # Clean up potential markdown formatting
            content = content.replace("```json", "").replace("```", "").strip()
            
            # Parse JSON
            data = json.loads(content)
            
            # Normalize structure (Just in case)
            cleaned_data = []
            if isinstance(data, dict): data = [data]
            
            for item in data:
                cleaned_data.append({
                    "instruction": item.get("instruction") or item.get("question"),
                    "input": "",
                    "output": item.get("output") or item.get("answer")
                })

            return cleaned_data

        except Exception as e:
            print(f"❌ Error in Groq generation: {e}")
            return []