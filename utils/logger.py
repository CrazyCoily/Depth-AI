import json
from datetime import datetime

LOG_FILE = "conversation_log.json"

def log_interaction(user_input: str, ai_output: str):
    entry = {
        "timestamp": datetime.now().isoformat(),
        "user": user_input,
        "ai": ai_output,
    }
    try:
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        data = []

    data.append(entry)

    with open(LOG_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
