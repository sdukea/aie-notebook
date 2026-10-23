"""
You have one prompt, three different LLM providers, and a system that formats the prompt for each provider, 
runs a test, and compares the results.
"""

import json
import time
import hashlib

"""
json - Convert Python dictionaries into JSON text.
time - Measure elapsed time and simulate a small delay.
hashlib - Generate a short fingerprint of a request.
"""

MODEL_CONFIGS = {
    "gpt-4o": {
        "provider": "openai",
        "model": "gpt-4o",
        "max_tokens": 2048,
        "context_window": 128_000,
    },
    "claude-3.5-sonnet": {
        "provider": "anthropic",
        "model": "claude-sonnet-5",
        "max_tokens": 2048,
        "context_window": 1_000_000,
    },
    "gemini-1.5-pro": {
        "provider": "google",
        "model": "gemini-2.5-pro",
        "max_tokens": 2048,
        "context_window": 1_000_000,
    },
}

# formatters – takes data in one structure and converts it into another structure

"""
OpenAI expects a request, which is a complete package you send to the API including the prompt and configuration

- the API cannot directly ingest a Python dictionary as a prompt (what build_prompt() returns)
- it needs input of a specific format (an API request), and the formatter helps convert the prompt (dict.) accordingly 

(OpenAI request format)
request = {
    "model": "gpt-4o",
    "messages": [
        {"role": "system", "content": "You are a Python tutor."},
        {"role": "user", "content": "Explain gradient descent."}
    ],
    "temperature": 0.3,
    "max_tokens": 2048
}
"""
def format_openai_requests(prompt):
    request = {
    "model": "gpt-4o",
    "messages": [
        {"role": "system", "content": "You are a Python tutor."},
        {"role": "user", "content": "Explain gradient descent."}
    ],
    "temperature": 0.3,
    "max_tokens": 2048
}