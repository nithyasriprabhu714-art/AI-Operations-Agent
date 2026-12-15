
from pathlib import Path
from rag_engine import build_knowledge_base, answer_question

# Read your existing sample document
file_path = Path.home() / "Documents" / "sample.txt"

with open(file_path, "r", encoding="utf-8") as file:
    document_text = file.read()

# Build the knowledge base
print("Creating knowledge base...")
knowledge_base = build_knowledge_base(document_text)

print("Knowledge base created!")
print("Number of chunks:", len(knowledge_base))

# Ask a question
question = "Which tasks are still pending?"

print("\nQuestion:", question)

answer = answer_question(question, knowledge_base)

print("\nAI Answer:")
print(answer)
