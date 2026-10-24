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
when using the OpenAI API, it needs an API request - a complete package containing the prompt (input) and configuration
parameters such as the model, temperature and token limit

- build_prompt() only returns the prompt (a Python dictionary) but the API expects a request with a particular schema
- data (input to the API) must conform to the API's expected schema, and formatters help accomplish this by converting
- the prompt to a provider-specific API request with the expected structure
- each model provider defines its own API request structure, so the prompt must be formatted accordingly

(OpenAI request format/structure)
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

def format_anthropic_request(prompt):
    return {
        "model": MODEL_CONFIGS["claude-3.5-sonnet"]["model"],
        "system": prompt["system"],
        "messages": [
            {"role": "user", "content": prompt["user"]},
        ],
        "temperature": prompt["temperature"],
        "max_tokens": MODEL_CONFIGS["claude-3.5-sonnet"]["max_tokens"],
    }

def format_google_request(prompt):
    return {
        "model": MODEL_CONFIGS["gemini-1.5-pro"]["model"],
        "contents": [
            {"role": "user", "parts": [{"text": f"{prompt['system']}\n\n{prompt['user']}"}]},
        ],
        "generationConfig": {
            "temperature": prompt["temperature"],
            "maxOutputTokens": MODEL_CONFIGS["gemini-1.5-pro"]["max_tokens"],
        },
    }

FORMATTERS = {
    "openai": format_openai_requests,
    "anthropic": format_anthropic_request,
    "google": format_google_request
}

# simulate an LLM call
def simulate_llm_call(model_name, request):
    time.sleep(0.01)

    request_JSON = json.dumps(request, sort_keys=True).encode()
    """
    json.dumps(request, sort_keys=True) - converts Python dict. to a JSON-formatted string representation
    .encode() - converts the string representation to bytes (for the next step - hash)
    """

    prompt_hash = None

# run prompt tests
def run_prompt_test(prompt, models=None):
    if models is None:
        models = list(MODEL_CONFIGS.keys())

    results = {}
    for model_name in models:
        config = MODEL_CONFIGS[model_name]
        formatter = FORMATTERS[config['provider']]
        request = formatter(prompt)
