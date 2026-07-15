
import gradio as gr
import requests

BACKEND_URL = "http://127.0.0.1:7860/cd"


def generate_email(topic):

    try:

        response = requests.post(
            BACKEND_URL,
            json={"topic": topic}
        )

        if response.status_code == 200:
            return response.json()["email"]

        return "Backend Error"

    except Exception as e:
        return str(e)


demo = gr.Interface(
    fn=generate_email,

    inputs=gr.Textbox(
        label="Enter Email Topic",
        placeholder="Example: Internship Request to Microsoft",
        lines=4
    ),

    outputs=gr.Textbox(
        label="Generated Email",
        lines=20
    ),

    title="AI Email Generator",

    description="""
Technology Used

Frontend : Gradio

Backend : FastAPI

AI : Gemini 2.5 Flash

Prompt Engineering

• Role Prompting

• Instruction Prompting

• Few-shot Prompting
"""
)

demo.launch()