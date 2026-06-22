import os
from dotenv import load_dotenv
from google import genai
from src.retrieve import search
import time
from google.genai.errors import ServerError

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def build_context(results):

    contexts = []

    docs = results["documents"][0]
    metas = results["metadatas"][0]

    for doc, meta in zip(
        docs,
        metas
    ):

        contexts.append(
            f"""
[Source: {meta['source']} | Chunk: {meta['chunk_id']}]

{doc}
"""
        )

    return "\n\n".join(
        contexts
    )

def generate_answer(query, k=3):

    results = search(query, k)

    print("\n===== RAW RETRIEVAL =====")
    print(results["documents"][0])

    context = build_context(results)

    print("\n===== CONTEXT =====")
    print(context)

    prompt = f"""
You are a RAG assistant.

Answer ONLY using the provided context.

Do not include citations or source lists in your answer.

If the answer is not present in the context, respond:

I could not find the answer in the provided documents.

Context:
{context}

Question:
{query}

Answer:
"""
    print("\n===== PROMPT =====")
    print(prompt)
    
    sources = []
    
    for meta in results["metadatas"][0]:
        sources.append(
            {
                "file": meta["source"],
                "chunk": meta["chunk_id"]
            }
        )

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash-lite",
                contents=prompt
            )
            
            break
        
        except ServerError:
            print(
                f"Retry {attempt + 1}/3..."
                )
            time.sleep(5)
        
    else:
        
        raise Exception(
            "Gemini unavailable."
        )

    return response.text, results, sources
   
def main():

    query = input(
        "\nAsk a question: "
    )

    answer, _, sources = generate_answer(
        query
    )

    print("\nANSWER:")
    print(answer)

    print("\nSOURCES:")

    for source in sources:

        print(
            f"- {source['file']} "
            f"(Chunk {source['chunk']})"
        )
        
if __name__ ==  "__main__":
    main()