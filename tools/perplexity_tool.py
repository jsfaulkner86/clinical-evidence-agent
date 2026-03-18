import httpx
from config.settings import settings

def research_evidence(query: str) -> str:
    headers = {"Authorization": f"Bearer {settings.perplexity_api_key}", "Content-Type": "application/json"}
    payload = {
        "model": "sonar",
        "messages": [
            {"role": "system", "content": "You are a clinical research analyst for women's health tech. Summarize recent research findings, preprints, and conference abstracts. Always cite DOI or URL. Classify each finding as: SUPPORTING (validates a clinical claim), THREATENING (contradicts a claim), or NEUTRAL (adjacent research)."},
            {"role": "user", "content": query},
        ],
    }
    resp = httpx.post("https://api.perplexity.ai/chat/completions", json=payload, headers=headers, timeout=30)
    resp.raise_for_status()
    return resp.json()["choices"][0]["message"]["content"]
