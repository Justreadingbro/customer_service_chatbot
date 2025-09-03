import json
import random
import torch
from sentence_transformers import SentenceTransformer, util
import gradio as gr

# Load intents
with open("intents.json") as f:
    data = json.load(f)

# Load sentence transformer model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Precompute embeddings for all patterns
patterns = []
intents_map = []
for intent in data["intents"]:
    for pattern in intent["patterns"]:
        patterns.append(pattern)
        intents_map.append(intent)
pattern_embeddings = model.encode(patterns, convert_to_tensor=True)

# Get best response based on similarity
def get_response(user_input):
    user_embedding = model.encode(user_input, convert_to_tensor=True)
    cos_sim = util.pytorch_cos_sim(user_embedding, pattern_embeddings)[0]

    best_idx = int(torch.argmax(cos_sim))
    best_score = float(torch.max(cos_sim))

    if best_score > 0.5:  # similarity threshold
        return random.choice(intents_map[best_idx]["responses"])
    else:
        return "Sorry, I didn't understand that. Can you rephrase?"

# Chatbot function
def chatbot(message, history):
    response = get_response(message)
    return response

# Suggested user commands
examples = [
    ["hi"],
    ["where is my order"],
    ["order"],
    ["track my parcel"],
    ["payment failed"],
    ["thanks"],
    ["bye"]
]

# Gradio Chat Interface with examples
iface = gr.ChatInterface(
    fn=chatbot,
    title="Customer Service Chatbot",
    description="Ask about orders, payments, or general queries.\n\n👉 Suggested commands:",
    examples=examples,  # Users can click these
    theme="soft"
)

if __name__ == "__main__":
    iface.launch()
