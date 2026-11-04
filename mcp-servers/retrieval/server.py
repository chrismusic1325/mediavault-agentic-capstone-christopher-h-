import json
from pathlib import Path

ALLOW = json.loads((Path(__file__).parent/"allow-list.json").read_text())
ORDER = ["public","internal","confidential"]

CORPUS = [
 {"id":"repository-authority","classification":"internal","text":"Repository state is authoritative when memory disagrees.","source":"memory/decision-001"},
 {"id":"stable-pagination-sql","classification":"internal","text":"Use deterministic ordering and MAX_PAGE_SIZE for stable pagination.","source":"lesson/stable-pagination"},
 {"id":"confidential-pagination-risk","classification":"confidential","text":"Confidential production risk details.","source":"restricted/risk"}
]

def retrieve(role, query):
    rule = ALLOW["retrieve"].get(role)
    if not rule or not rule.get("granted"):
        raise PermissionError("authorization_denied")
    ceiling = ORDER.index(rule["classification_ceiling"])
    visible = [d for d in CORPUS if ORDER.index(d["classification"]) <= ceiling]
    terms = query.lower().split()
    ranked = sorted(visible, key=lambda d: sum(t in d["text"].lower() for t in terms), reverse=True)
    return ranked[:3]
