import re

def extract_features(text):
    return {
        "has_link": bool(re.search(r"http", text)),
        "urgent_words": any(word in text.lower() for word in ["urgent", "verify", "click"]),
        "money_terms": any(word in text.lower() for word in ["bank", "account", "password"]),
        "length": len(text)
    }
