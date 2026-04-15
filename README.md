# Local AI Coding Assistant

## Model Used
deepseek-coder:1.3b (via Ollama)

## Setup Instructions

1. Install Ollama
2. Pull model:
   ollama pull deepseek-coder:1.3b

3. Install dependencies:
   pip install -r requirements.txt

4. Run:
   ollama serve
   python app/main.py

## Features
- Runs fully locally
- Generates coding solutions
- Simple Gradio UI