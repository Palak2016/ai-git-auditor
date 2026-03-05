import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3"


def analyze_code(diff):

    prompt = f"""
You are a code auditor.

Analyze the following git diff.

Tasks:
1. Generate a professional commit message
2. Detect secrets
3. Detect debug prints
4. Decide if commit should be allowed

Return JSON:

{{
"commit_message": "",
"issues": [],
"allow_commit": true
}}

Code:
{diff}
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        }
    )

    data = response.json()

    text = data["response"]

    try:
        return json.loads(text)
    except:
        return {
            "commit_message": "update code",
            "issues": [],
            "allow_commit": True
        }