"""Grok-powered chat app demo."""
import os, json, urllib.request

def ask_grok(prompt, model="grok-4"):
    req = urllib.request.Request(
        "https://api.x.ai/v1/chat/completions",
        data=json.dumps({"model": model, "messages": [{"role": "user", "content": prompt}]}).encode(),
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {os.environ['XAI_API_KEY']}"},
    )
    with urllib.request.urlopen(req) as r:
        return json.load(r)["choices"][0]["message"]["content"]

if __name__ == "__main__":
    print(ask_grok("Hello from a builder demo!"))
