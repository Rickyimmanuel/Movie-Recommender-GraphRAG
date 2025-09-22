# config.py

# Neo4j database connection details
NEO4J_URI = "bolt://20.244.29.230:7687"
NEO4J_USER = "neo4j"
NEO4J_PASSWORD = "Rickaustin123@!"

SCHEMA_PATH = "schema.txt"

# LLM model names (for LangChain Ollama)
T2C_MODEL = "llama3"             # or any model installed in Ollama for Cypher generation
SUMMARIZER_MODEL = "llama3"      # or any model used for summarization
