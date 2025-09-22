from generate_cypher import generate_cypher
from query_neo4j import run_cypher_and_get_results
from summarize_response import summarize_recommendations
from config import SCHEMA_PATH

# Load schema from file
with open(SCHEMA_PATH, 'r', encoding='utf-8') as f:
    schema = f.read()

while True:
    question = input("\n❓ Ask a question (or type 'exit'): ")
    if question.lower() == 'exit':
        print("👋 Exiting. Have a great day!")
        break

    try:
        # Step 1: Generate Cypher
        cypher = generate_cypher(question, schema)

        # 🧹 Remove backticks if present
        if cypher.startswith("```") and cypher.endswith("```"):
            cypher = cypher.strip("`").strip()

        print(f"\n🔎 Final Cypher Query:\n{cypher}")

        # Step 2: Run Cypher on Neo4j
        results = run_cypher_and_get_results(cypher)

        if not results:
            print("⚠️ No results found for this query.")
            continue

        # Step 3: Summarize results
        summary = summarize_recommendations(results)
        print("\n📝 Answer:\n", summary)

    except Exception as e:
        print(f"\n❌ Error: {e}")
