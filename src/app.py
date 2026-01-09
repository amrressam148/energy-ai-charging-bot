import ollama
import sys

def chat_local():
    model_name = "energy-bot"
    
    print(f"🔌 Energy AI Chatbot (Running LOCALLY - Precision Mode)")
    print("-------------------------------------------------------")
    print("Type 'exit' to quit.\n")

    while True:
        try:
            user_input = input("You: ")
            if not user_input: continue
            
            if user_input.lower() in ["exit", "quit", "bye"]:
                print("👋 Salam!")
                break

            print("🤖 Bot is thinking...", end=" ", flush=True)

            
            # Alpaca Prompt Format
            prompt = f"""Below is an instruction that describes a task, paired with an input that provides further context. Write a response that appropriately completes the request.

### Instruction:
{user_input}

### Response:
"""
            
            # بنستخدم generate بدل chat عشان نتحكم في النص بالظبط
            response = ollama.generate(
                model=model_name, 
                prompt=prompt,
                options={
                    "temperature": 0.1,  # قللنا الحرارة عشان يبطل تأليف
                    "stop": ["### Instruction", "### Request"] # فرامل الطوارئ
                }
            )
            
            bot_reply = response['response']
            
            print(f"\r🤖 Energy Bot: {bot_reply}\n")

        except Exception as e:
            print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    chat_local()