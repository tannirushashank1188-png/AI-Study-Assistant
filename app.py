import os
import gradio as gr
from google import genai

MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")


def build_prompt(message, history, personality):
    if personality == "Friendly":
        style = (
            "You are a friendly, patient AI study assistant. "
            "Explain concepts in simple language, use small examples, "
            "and encourage the student."
        )
    else:
        style = (
            "You are an academic AI study assistant. Give accurate, "
            "well-organized explanations with definitions, key points, "
            "examples, and concise conclusions where useful."
        )

    conversation = [style, "\nConversation so far:"]
    for item in (history or [])[-12:]:
        if isinstance(item, dict):
            role = item.get("role", "user")
            content = item.get("content", "")
        elif isinstance(item, (list, tuple)) and len(item) == 2:
            role, content = "user", item[0]
        else:
            continue

        if isinstance(content, str) and content.strip():
            label = "Student" if role == "user" else "Assistant"
            conversation.append(f"{label}: {content}")

    conversation.append(f"Student: {message}")
    conversation.append("Assistant:")
    return "\n".join(conversation)


def respond(message, history, personality):
    message = (message or "").strip()
    if not message:
        return "Please enter a question."

    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return (
            "GEMINI_API_KEY is not configured. Add your Gemini API key "
            "to the environment variables or your Hugging Face Space secrets."
        )

    try:
        client = genai.Client(api_key=api_key)
        prompt = build_prompt(message, history, personality)
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt,
        )
        answer = getattr(response, "text", None)
        return answer.strip() if answer else "I couldn't generate a response. Please try again."
    except Exception as exc:
        return f"Something went wrong while contacting Gemini: {exc}"


with gr.Blocks(title="AI Study Assistant", theme=gr.themes.Soft()) as demo:
    gr.Markdown(
        """
        # 📚 AI Study Assistant
        Ask questions, understand difficult topics, and prepare for exams.
        Choose how you want the assistant to explain things.
        """
    )

    with gr.Row():
        personality = gr.Radio(
            choices=["Friendly", "Academic"],
            value="Friendly",
            label="Explanation style",
        )

    chat = gr.ChatInterface(
        fn=respond,
        additional_inputs=[personality],
        chatbot=gr.Chatbot(height=460),
        textbox=gr.Textbox(
            placeholder="Ask a study question...",
            lines=2,
            label="Your question",
        ),
        title="Chat with your study assistant",
        description="Tip: Ask for definitions, examples, step-by-step explanations, or exam-ready answers.",
    )

    gr.Markdown(
        "🔐 Your Gemini API key is read from the `GEMINI_API_KEY` environment variable. "
        "Do not paste it into this file or commit it to GitHub."
    )


if __name__ == "__main__":
    demo.launch()
