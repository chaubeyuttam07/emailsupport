# src/response_generator.py
import os
from typing import Dict

OPENAI_KEY = os.environ.get("OPENAI_API_KEY")

def _simple_template(email, processed):
    tone = "We are sorry to hear that" if processed["sentiment"] == "negative" else "Thanks for reaching out"
    body = f"""{tone},

Thanks for contacting us about: {email.get('subject')}

Summary of your issue:
{processed.get('summary')}

Next steps:
1) We are looking into this and will update you within 24 hours.
2) If you can share any additional information (order id, screenshots), please reply.

Regards,
Support Team
"""
    return body

try:
    import openai
    OPENAI_AVAILABLE = True
except Exception:
    OPENAI_AVAILABLE = False

def _build_prompt(email, processed, kb_snippets=None):
    kb_text = "\n".join(kb_snippets) if kb_snippets else "No KB available"
    prompt = f"""
You are a helpful customer support agent. Write a concise (<=180 words), professional reply.

Customer subject: {email.get('subject')}
Customer body: {email.get('body')}

Sentiment: {processed.get('sentiment')}
Priority: {processed.get('priority_label')}

Knowledge base:
{kb_text}

Reply:
"""
    return prompt

class ResponseGenerator:
    def __init__(self):
        pass

    def generate_response(self, email: Dict, processed: Dict, kb_snippets=None) -> str:
        if OPENAI_KEY and OPENAI_AVAILABLE:
            try:
                openai.api_key = OPENAI_KEY
                prompt = _build_prompt(email, processed, kb_snippets)
                resp = openai.ChatCompletion.create(
                    model=os.environ.get("OPENAI_MODEL", "gpt-4o-mini"),
                    messages=[{"role": "system", "content": "You are a helpful support agent."},
                              {"role": "user", "content": prompt}],
                    max_tokens=250,
                    temperature=0.2
                )
                return resp["choices"][0]["message"]["content"].strip()
            except Exception:
                pass
        return _simple_template(email, processed)
