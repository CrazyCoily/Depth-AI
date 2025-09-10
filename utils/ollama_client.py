import ollama
from prompts.ollama_prompt import DEPTH_AI_PROMPT



messages = [
    {"role": "system", "content": DEPTH_AI_PROMPT}
]

def ask_ollama(prompt: str, model: str = "llama3") -> str:
    """Send a prompt to Ollama and return the response text."""

    # Add user message to memory
    messages.append({"role": "user", "content": prompt})

    response = ollama.chat(
        model=model,
        messages=messages
    )

    reply = response["message"]["content"].strip()

    # Add AI response to memory
    messages.append({"role": "assistant", "content": reply})

    return reply




def run_repl():
    print("Depth AI: Strict thinking coach. Type 'exit' to quit.\n")
    while True:
        user_input = input("You: ")
        if user_input.lower() in {"exit", "quit"}:
            print("Depth AI: Discipline is a choice. See you next time.")
            break

        try:
            response = ask_ollama(user_input)
            print(f"\nDepth AI: {response}\n")
        except Exception as e:
            print(f"[Error] {e}")