# src/email_processor.py
import re
from typing import Dict, Any

try:
    from transformers import pipeline
    _sent_pipeline = pipeline("sentiment-analysis")
except Exception:
    _sent_pipeline = None

PHONE_RE = re.compile(r"(\+?\d[\d\-\s]{7,}\d)")
EMAIL_RE = re.compile(r"[\w\.-]+@[\w\.-]+\.\w+")
ORDER_RE = re.compile(r"(?:order|ord|#)\s*([A-Z0-9\-]{3,20})", re.I)

CRITICAL_KEYWORDS = {
    "urgent", "immediately", "asap", "critical",
    "cannot access", "can't access", "unable to access",
    "down", "outage", "payment failed", "refund",
    "locked", "blocked"
}

class EmailProcessor:
    def __init__(self):
        pass

    def sentiment(self, text: str) -> str:
        if not text:
            return "neutral"
        if _sent_pipeline:
            try:
                r = _sent_pipeline(text[:512])[0]
                label = r.get("label", "").lower()
                if label.startswith("neg"):
                    return "negative"
                if label.startswith("pos"):
                    return "positive"
            except Exception:
                pass

        neg_words = ["not", "can't", "cannot", "frustrat", "angry",
                     "disappoint", "error", "issue", "problem", "fail"]
        pos_words = ["thanks", "thank you", "great", "happy",
                     "good", "fixed", "resolved"]

        t = text.lower()
        neg = sum(t.count(w) for w in neg_words)
        pos = sum(t.count(w) for w in pos_words)

        if neg > pos and neg > 0:
            return "negative"
        if pos > neg and pos > 0:
            return "positive"
        return "neutral"

    def extract(self, text: str) -> Dict[str, Any]:
        phones = [re.sub(r"[^\d+]", "", p) for p in PHONE_RE.findall(text)]
        emails = EMAIL_RE.findall(text)
        orders = ORDER_RE.findall(text)
        return {"phones": phones, "emails": emails, "order_ids": orders}

    def priority(self, text: str, sentiment: str, is_paid=False) -> Dict[str, Any]:
        score = 0.0
        t = text.lower()
        if any(k in t for k in CRITICAL_KEYWORDS):
            score += 3.0
        if "login" in t or "password" in t or "payment" in t or "billing" in t or "refund" in t:
            score += 2.0
        if sentiment == "negative":
            score += 1.5
        if is_paid:
            score += 1.0

        label = "Urgent" if score >= 3.0 else "Not urgent"
        return {"score": round(score, 2), "label": label}

    def summarize(self, text: str, max_len: int = 200) -> str:
        import re
        s = re.split(r'(?<=[.!?])\s+', text.strip())
        return (" ".join(s[:2]))[:max_len] if s else text[:max_len]

    def process_email(self, email: Dict[str, Any], is_paid: bool = False) -> Dict[str, Any]:
        text = (email.get("subject", "") or "") + "\n" + (email.get("body", "") or "")
        sent = self.sentiment(text)
        extracted = self.extract(text)
        priority = self.priority(text, sent, is_paid=is_paid)
        summary = self.summarize(text)
        return {
            "sentiment": sent,
            "extracted": extracted,
            "priority_score": priority["score"],
            "priority_label": priority["label"],
            "summary": summary
        }
