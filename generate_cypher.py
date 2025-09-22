from config import T2C_MODEL
from langchain_ollama import OllamaLLM  # Updated to latest adapter

def generate_cypher(question: str, schema: str) -> str:
    prompt = f"""
You are a strict Cypher query generator. 
Only use node labels, relationship types, and properties mentioned in the schema.

⚠️ Never make up relationships or properties.
⚠️ Do NOT include explanations or markdown/code formatting like ``` — only the raw Cypher query.

Schema:
{schema}

User Question:
{question}

Generate a valid Cypher query that answers the user's question using only the above schema. 
Use double quotes (") for all string values. Return only the Cypher query.
"""

    model = OllamaLLM(model=T2C_MODEL)
    response = model.invoke(prompt).strip()

    # Remove wrapping quotes or markdown
    cypher = response.replace("```cypher", "").replace("```", "").strip()

    # Final cleanup: replace stray single quotes
    cypher = cypher.replace("'", '"')

    print(f"\n🔎 Final Cleaned Cypher Query:\n{cypher}")
    return cypher
