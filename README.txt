------------------------------------------------------------
DESCRIPTION
------------------------------------------------------------

This project demonstrates how to:
- Download and run local Large Language Models (LLMs) using Ollama
- Interact with LLMs through a Python-based command-line application
- Evaluate multiple models (deepseek-coder, mistral, and llama3)
- Detect and flag hallucinations in model outputs
- Build a useful and user-friendly tool for local inference

------------------------------------------------------------
HOW TO RUN
------------------------------------------------------------

1. Install Ollama from: https://ollama.com
2. Pull the required models by running:

   ollama pull deepseek-coder
   ollama pull mistral
   ollama pull llama3

3. Make sure you are in the project directory, then run:

   python3 app.py

4. Follow the prompts:
   - Choose a model (1/2/3)
   - Type your query
   - View the model's response
   - Indicate if the response was helpful or hallucinated

------------------------------------------------------------
REQUIREMENTS
------------------------------------------------------------

- Python 3.8 or newer
- Ollama installed and configured
- No third-party libraries needed (uses built-in Python modules)

------------------------------------------------------------
FEATURES
------------------------------------------------------------

- Model selection (deepseek-coder, mistral, llama3)
- Text-based input and output interface
- Basic hallucination detection using keyword matching
- User feedback logging (whether the model response was accurate)

------------------------------------------------------------
NOTES
------------------------------------------------------------

- This project runs entirely locally with no internet access required.
- Hallucination detection is basic and designed for demonstration only.
- All feedback and usage logs are kept local for review.