# NSSA 102 Final Project: Sentiment Analysis AI Service

A lightweight, containerized sentiment analysis web application built with Gradio and Hugging Face Transformers. It classifies short English text as **POSITIVE** or **NEGATIVE** with a confidence score.

## Live Demo & Docker Hub
- **Public App URL:** https://huggingface.co/spaces/urejsa/nssa102-sentiment
- **Docker Hub Image:** https://hub.docker.com/r/urejsa/nssa102-sentiment

## Model & Guardrails
- **Model:** `distilbert-base-uncased-finetuned-sst-2-english` (lightweight, ~260 MB)
- **Safety & Privacy:** Enforces a 500-character input limit and stores no personal data.

## How to Run Locally with Docker

```bash
docker run -p 7860:7860 urejsa/nssa102-sentiment:latest
```

Then open `http://localhost:7860` in your browser.

## CONTRIBUTIONS
- **Urejsa:** Built the Gradio web app (`app.py`) with the 500-character safety guardrail, configured `requirements.txt`, optimized the `Dockerfile` for CPU-only PyTorch, and built/pushed the container image to Docker Hub (`urejsa/nssa102-sentiment`).
- **Melek:** Deployed and configured the live ZeroGPU Space on Hugging Face (`import spaces` / `@spaces.GPU`), tested the live web app and local container, compiled the public GitHub repository and `README.md`, and prepared the final pitch deck slides.
