from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import APIKeyHeader  # Used to create the "Authorize" lock button in Swagger
from pydantic import BaseModel
import ollama

# Initialize FastAPI application
app = FastAPI(
    title="Energy AI Chatbot API",
    description="API for querying the EV Charging Station fine-tuned model",
    version="1.0.0"
)

# Static API key (for demo purposes)
API_KEY = "energy_secret_123"

# This creates the API Key authentication field in Swagger UI
api_key_header = APIKeyHeader(name="x-api-key", auto_error=True)

# Request body schema
class ChatRequest(BaseModel):
    prompt: str

# Dependency function to verify the API key
async def verify_api_key(api_key: str = Depends(api_key_header)):
    # Check if the provided API key is valid
    if api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API Key ❌")
    return api_key

# Chat endpoint protected by API key authentication
@app.post("/chat", tags=["Inference"])
async def chat_endpoint(
    request: ChatRequest,
    api_key: str = Depends(verify_api_key)
):
    model_name = "energy-bot"

    # Format the prompt in instruction-style (used for fine-tuned models)
    formatted_prompt = f"""
Below is an instruction that describes a task, paired with an input that provides further context.
Write a response that appropriately completes the request.

### Instruction:
{request.prompt}

### Response:
"""

    try:
        # Log the received prompt
        print(f"📩 Received request: {request.prompt}")

        # Generate response using Ollama
        response = ollama.generate(
            model=model_name,
            prompt=formatted_prompt,
            options={
                "temperature": 0.1,  # Low temperature for more deterministic output
                "stop": ["### Instruction", "### Request"]  # Stop tokens
            }
        )

        # Return structured API response
        return {
            "status": "success",
            "bot_response": response["response"].strip(),
            "model_used": model_name
        }

    except Exception as e:
        # Handle any unexpected server errors
        raise HTTPException(status_code=500, detail=str(e))

# Health check endpoint
@app.get("/")
def home():
    return {
        "message": "🔋 Energy AI API is running. Visit /docs to test the API."
    }
