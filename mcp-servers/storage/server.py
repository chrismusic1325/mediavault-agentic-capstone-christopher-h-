import json, os
from pathlib import Path

ALLOW = json.loads((Path(__file__).parent/"allow-list.json").read_text())
STORE = {}

def authorize(role, operation):
    if role not in ALLOW.get(operation, []):
        raise PermissionError(f"authorization_denied: {role} may not call {operation}")

def update_entry(role, key, value):
    authorize(role, "update_entry")
    STORE[key] = value
    return {"ok": True, "key": key}

def read_entry(role, key):
    authorize(role, "read_entry")
    return {"key": key, "value": STORE.get(key)}
