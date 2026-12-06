from ollama import Client

# Connect to Ollama on this computer
local_server = Client(host="http://127.0.0.1:11434")

# One question and two notes, converted together
three_lines = ["Can my puppy eat cocoa?", "Chocolate is toxic for dogs.", "Fish tanks need a working filter."]
embed_result = local_server.embed(model="nomic-embed-text", input=three_lines)
asked, toxic, aquarium = embed_result.embeddings

# Bigger result means closer meaning
def closeness(left_side, right_side):
    return sum(x * y for x, y in zip(left_side, right_side))

# Compare the question with each note
print("chocolate note:", closeness(asked, toxic))
print("fish note:", closeness(asked, aquarium))