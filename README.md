# mini-rag

A small pet-care Q&A assistant built from scratch to learn RAG (Retrieval-Augmented Generation).
It runs fully on your computer with a local LLM (Ollama).

## How it works

1. Notes are read from the `.txt` files in `notes/` (one note per line).
2. Every note and the user's question are turned into embeddings (`nomic-embed-text`).
3. The closest note is found by comparing the numbers.
4. If the score is below a measured pass mark, the app says "I don't know".
5. Otherwise a local LLM (`qwen2.5-coder:7b`) answers using only that note.
6. The source (file name and line) is printed by the code, not by the LLM.

## Run it

```
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
ollama pull nomic-embed-text
ollama pull qwen2.5-coder:7b
python rag.py
```

## Example

```
Ask a pet question: Can my puppy eat cocoa?
Answer: No, your puppy cannot eat cocoa as it is toxic for them.
Source: dogs.txt (line 2)
```

## Notes

- The pass mark (`0.62`) was chosen by measuring scores of relevant and irrelevant questions with `measure.py`.
- If `OLLAMA_HOST` is set to `0.0.0.0` on your machine, the code still works because the client uses `127.0.0.1` directly.