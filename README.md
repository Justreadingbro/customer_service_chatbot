---
title: Customer Service Chatbot
emoji: 📊
colorFrom: yellow
colorTo: purple
sdk: gradio
sdk_version: 5.44.1
app_file: app.py
pinned: false
license: mit
short_description: NLP-based Customer Service Chatbot with Gradio UI
---
# Customer Service Chatbot 🤖

A simple **NLP-based Customer Service Chatbot** using 
[Sentence Transformers](https://www.sbert.net/) and [Gradio](https://gradio.app/).

### Features
- Understands natural language queries (not just keywords).
- Handles greetings, order tracking, payments, and polite phrases.
- Chat-style UI using Gradio, ready for Hugging Face Spaces.

### Run locally
```bash
pip install -r requirements.txt
python app.py
```
[Live Demo](https://huggingface.co/spaces/justreadingbro/customer_service_chatbot)
