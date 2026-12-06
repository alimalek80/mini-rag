from ollama import Client
from pathlib import Path

local_server = Client(host="http://127.0.0.1:11434")
pet_notes = []
for one_path in Path("notes").glob("*.txt"):
    pet_notes += one_path.read_text(encoding="utf-8").splitlines()
stored_vectors = local_server.embed(model="nomic-embed-text", input=pet_notes).embeddings

# Questions our notes can answer, and questions they cannot
good_questions = ["Can my puppy eat cocoa?", "How often should a dog walk?", "What do bunnies eat?", "Does my kitten need a litter box?"]
bad_questions = ["When is football clean useful?", "Who won the football match?", "What is the capital of France?", "How do I fix my car?"]

for one_question in good_questions + bad_questions:
    asked_numbers = local_server.embed(model="nomic-embed-text", input=one_question).embeddings[0]
    best_points = max(sum(x * y for x, y in zip(asked_numbers, one_vector)) for one_vector in stored_vectors)
    print(round(best_points, 2), one_question)