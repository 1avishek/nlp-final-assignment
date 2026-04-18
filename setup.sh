#!/bin/bash

# Update and install dependencies
sudo apt update && sudo apt install -y curl python3-pip

# Install Ollama
curl -fsSL https://ollama.com/install.sh | sh

'''Start Ollama service (it usually auto-starts)'''
ollama serve &

'''Pull some base models'''
ollama pull mistral
ollama pull llama3
ollama pull deepseek-coder


pip3 install -r requirements.txt

echo "✅ Setup complete! You can now run main.py"
