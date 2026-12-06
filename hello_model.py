# Import the chat function from the ollama library
from ollama import chat, Client

# Point the client to Ollama on this computer
local_server = Client(host="http://127.0.0.1:11434")

# Send one message to the local model
model_reply = local_server.chat(
    model="qwen2.5-coder:7b",
    messages=[{"role": "user", "content": "Say hello to a cat owner."}],
)

# Print only the text of the answer
print(model_reply.message.content)