import json, math, re
from collections import Counter
from pathlib import Path
ALLOW=json.loads((Path(__file__).parent/"allow-list.json").read_text())
ORDER=["public","internal","confidential"]
CORPUS=[
 {"id":"repository-authority","classification":"internal","text":"Repository state is authoritative when memory disagrees. Inspect current branch and verify prerequisites.","source":"memory/decision-001"},
 {"id":"stable-pagination-sql","classification":"internal","text":"Use deterministic ordering and MAX_PAGE_SIZE for stable pagination. SQL limit offset page size.","source":"lesson/stable-pagination"},
 {"id":"confidential-pagination-risk","classification":"confidential","text":"Confidential production risk details. Restricted pagination incident.","source":"restricted/risk"}]
def tokens(t): return re.findall(r"[a-z0-9_]+",t.lower())
def retrieve(role,query):
    rule=ALLOW["retrieve"].get(role)
    if not rule or not rule.get("granted"): raise PermissionError("authorization_denied")
    ceiling=ORDER.index(rule["classification_ceiling"])
    docs=[d for d in CORPUS if ORDER.index(d["classification"])<=ceiling]
    # Sparse TF-IDF vector embeddings, cosine similarity; not neural embeddings.
    counts=[Counter(tokens(d["text"])) for d in docs]
    q=Counter(tokens(query))
    vocab=set().union(*counts,q)
    idf={w:math.log((1+len(docs))/(1+sum(w in c for c in counts)))+1 for w in vocab}
    def vec(c): return {w:n*idf[w] for w,n in c.items()}
    def sim(a,b):
        den=math.sqrt(sum(v*v for v in a.values())*sum(v*v for v in b.values()))
        return sum(v*b.get(w,0) for w,v in a.items())/den if den else 0
    ranked=[dict(d,score=sim(vec(c),vec(q)),citation=d["source"]+"#chunk-1",method="tfidf-cosine") for d,c in zip(docs,counts)]
    return sorted(ranked,key=lambda d:(-d["score"],d["id"]))[:3]
