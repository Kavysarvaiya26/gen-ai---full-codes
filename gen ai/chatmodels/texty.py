from dotenv import load_dotenv

load_dotenv()

from langchain.chat_models import init_chat_model 

model = init_chat_model(
    "llama-3.3-70b-versatile",
    model_provider="groq"
)
 
response = model.invoke("What is the capital of india?")

print(response)