import gradio as gr
import requests

def summarize_notes(notes):
    response = requests.post(
        "http://127.0.0.1:5000/summarize",
        json={"notes": notes}
    )

    return response.json()["summary"]

demo = gr.Interface(
    fn=summarize_notes,
    inputs=gr.Textbox(
        lines=10,
        label="Paste Study Notes"
    ),
    outputs=gr.Textbox(
        lines=10,
        label="Summary"
    ),
    title="AI Study Assistant"
)

demo.launch()