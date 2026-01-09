import os
from groq import Groq

def chat_with_groq():
    # ---------------------------------------------------------
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("❌ Error: Please set GROQ_API_KEY environment variable.")
        return
    # Initialize Groq client
    client = Groq(api_key=api_key)
    
    # Use the powerful LLaMA 3.3 model (70B parameters)
    model_name = "llama-3.3-70b-versatile"

    print("🔋 Energy AI Chatbot (Powered by Groq Cloud) - Type 'exit' to quit")
    print("------------------------------------------------------------------")
    
    # Initialize conversation memory (System Prompt)
    messages = [
        {
            "role": "system",
            "content": (
                "You are a helpful AI assistant specialized in Electric Vehicle (EV) "
                "charging stations. Answer questions clearly based on your training."
            )
        }
    ]

    while True:
        # Read user input
        user_input = input("\nYou: ")
        
        # Exit condition
        if user_input.lower() in ["exit", "quit", "bye"]:
            print("👋 Goodbye!")
            break

        # Add user message to conversation history
        messages.append({"role": "user", "content": user_input})

        print("🤖 Bot is thinking...", end="", flush=True)

        try:
            # Send conversation to Groq API
            chat_completion = client.chat.completions.create(
                messages=messages,
                model=model_name,
                temperature=0.5,   # Controls randomness
                max_tokens=1024,   # Maximum length of response
            )

            # Extract the assistant's reply
            bot_reply = chat_completion.choices[0].message.content
            
            # Print bot response
            print(f"\r🤖 Energy Bot: {bot_reply}")
            
            # Save assistant response to conversation memory
            messages.append({"role": "assistant", "content": bot_reply})
            
        except Exception as e:
            # Handle API or runtime errors
            print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    chat_with_groq()
