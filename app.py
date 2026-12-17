import gradio as gr
from transformers import pipeline

# Load the Hugging Face CPU model
classifier = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)

MAX_CHARS = 500

def analyze_text(text):
    if not text or not text.strip():
        return "Please enter a sentence to analyze."
    
    # Safety requirement: enforce input length limit
    if len(text) > MAX_CHARS:
        return f"Input too long! Please keep your text under {MAX_CHARS} characters (you entered {len(text)})."
    
    # Run inference in memory only (nothing is saved or logged)
    result = classifier(text)[0]
    label = result["label"]
    score = round(result["score"] * 100, 1)
    return f"Prediction: {label} ({score}% confidence)"

demo = gr.Interface(
    fn=analyze_text,
    inputs=gr.Textbox(
        lines=4,
        placeholder="Type a short review or message (max 500 characters)...",
        label="Your Text"
    ),
    outputs=gr.Textbox(label="Result"),
    title="Sentiment Analysis AI Service",
    description="Enter a short message or review to check if it is Positive or Negative. No personal data is stored. Max 500 characters."
)

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860)