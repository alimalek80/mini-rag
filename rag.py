from ollama import Client
from pathlib import Path

local_server = Client(host="http://127.0.0.1:11434")

# Collect the notes, and remember the file name and line number of each one
pet_notes = []
note_sources = []
for one_path in Path("notes").glob("*.txt"):
    raw_text = one_path.read_text(encoding="utf-8")
    for line_number, one_line in enumerate(raw_text.splitlines(), start=1):
        pet_notes.append(one_line)
        note_sources.append(f"{one_path.name} (line {line_number})")


# Turn all the notes into numbers
notes_result = local_server.embed(model="nomic-embed-text", input=pet_notes)
stored_vectors = notes_result.embeddings

# Ask the user to type a question
user_question = input("Ask a pet question: ")

# Bigger result means closer meaning
def closeness(left_side, right_side):
    return sum(x * y for x, y in zip(left_side, right_side))

# Turn the question into numbers
asked_numbers = local_server.embed(model="nomic-embed-text", input=user_question).embeddings[0]

# Give every note a score and keep the best one
winner_note = ""
winner_source = ""
top_score = 0
for single_note, one_vector, one_source in zip(pet_notes, stored_vectors, note_sources):
    points = closeness(asked_numbers, one_vector)
    if points > top_score:
        top_score = points
        winner_note = single_note
        winner_source = one_source

pass_mark = 0.62
if top_score > pass_mark:
    instruction = (
        f"Note: {winner_note}\n"
        f"Question: {user_question}\n"
        "Answer in one full, friendly sentence, using only the note above. "
        "If the note does not answer the question, say: I don't know."
    )
    model_reply = local_server.chat(
        model="qwen2.5-coder:7b",
        messages=[{"role": "user", "content": instruction}],
    )
    print("Answer:", model_reply.message.content)
    print("Source:", winner_source)
else:
    print("Sorry, I don't know.")