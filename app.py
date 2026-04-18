import subprocess

# Available models
models = {
    "1": "deepseek-coder",
    "2": "mistral",
    "3": "llama3"
}

def run_model(model_name, input_data):
    command = f"ollama run {model_name}"
    try:
        result = subprocess.run(command, input=input_data, shell=True, capture_output=True, text=True, check=True)
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        return f"Error: {e.stderr.strip()}"

def detect_possible_hallucination(response):
    # Keywords that might indicate hallucination or AI limitations
    hallucination_keywords = [
        "as an AI", "I don't have access", "real-time", "streaming", "internet", "live data", "future", "cannot browse"
    ]
    for keyword in hallucination_keywords:
        if keyword.lower() in response.lower():
            return True
    return False

if __name__ == "__main__":
    print("Available models:")
    for key, model in models.items():
        print(f"{key}. {model}")
    
    selected = input("Choose a model (1/2/3): ").strip()
    model_name = models.get(selected)

    if not model_name:
        print("Invalid selection. Exiting.")
        exit(1)

    input_text = input("Enter your query for the model: ").strip()
    output = run_model(model_name, input_text)
    
    print("\nModel Output:\n", output)

    # Detect and warn about hallucination
    if detect_possible_hallucination(output):
        print("\n⚠️ WARNING: This response may contain hallucinated or AI-generated content.\n")

    # Feedback loop
    feedback = input("Was this response accurate and useful? (yes/no): ").strip().lower()
    if feedback == "no":
        print("Thanks! We'll try to improve future responses.")
    else:
        print("Great! Glad it helped.")
