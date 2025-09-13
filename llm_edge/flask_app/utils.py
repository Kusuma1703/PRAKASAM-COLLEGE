import subprocess

def concatenate_content(query):
    """
    Simulates content retrieval. Here we use the query as content.
    For actual RAG, integrate offline vector DBs or PDFs.
    """
    return f"User Query:\n{query}\n\n"

def generate_answer(content, query, chat_history=None):
    """
    Generates an answer using Ollama via subprocess call (bypasses PATH issues).
    """

    # Build the prompt
    prompt = "You are a helpful assistant.\n\n"

    # Add limited chat history for context
    if chat_history:
        for exchange in chat_history[-5:]:
            prompt += f"User: {exchange['query']}\n"
            prompt += f"Assistant: {exchange['answer']}\n"

    # Add the current user question
    prompt += f"\nUser: {query}\nAssistant:"

    try:
        # Direct path to Ollama executable
        result = subprocess.run(
            ["/usr/local/bin/ollama", "run", "mistral"],
            input=prompt.encode("utf-8"),
            stdout=subprocess.PIPE
        )
        return result.stdout.decode("utf-8").strip()

    except Exception as e:
        print(f"Ollama subprocess error: {e}")
        return "Sorry, I couldn't generate a response due to an error."
