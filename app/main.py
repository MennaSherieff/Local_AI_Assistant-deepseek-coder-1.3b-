import requests
import gradio as gr

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "deepseek-coder:1.3b"

def generate_code(prompt):
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)

    if response.status_code == 200:
        return response.json()["response"]
    else:
        return f"Error: {response.text}"


with gr.Blocks() as app:
    gr.Markdown("# 💻 Local Coding AI Assistant")

    with gr.Row():
        input_box = gr.Textbox(
            label="Enter your coding request",
            placeholder="Write a Python function to reverse a string...",
            lines=4
        )

    output_box = gr.Textbox(
        label="Generated Code",
        lines=15
    )

    generate_btn = gr.Button("Generate")

    generate_btn.click(
        fn=generate_code,
        inputs=input_box,
        outputs=output_box
    )

app.launch()