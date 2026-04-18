import subprocess

def ask_llm(prompt, model="mistral"):
    process = subprocess.Popen(
        ['ollama', 'run', model],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    output, error = process.communicate(input=prompt.encode())
    return output.decode()

def main():
    print("🧠 Offline Chat with Local LLM")
    while True:
        question = input("You: ")
        if question.lower() in ["exit", "quit"]:
            break
        reply = ask_llm(question)
        print("\n🤖 LLM:\n", reply)
        print("-" * 50)

if __name__ == "__main__":
    main()
