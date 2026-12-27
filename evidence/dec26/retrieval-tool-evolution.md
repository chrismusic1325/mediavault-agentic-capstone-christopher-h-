# Archived tool-evolution development evidence (not active branch runtime)
Original server exact SHA from GitHub blob: e12d94cdc5acf7b3953d7206621438692f26e661, at base 1e8131e93e74f29a01f9ae79f631375ca33154cb. The local pre-change server matched the GitHub content byte-for-byte.
Revised previously tested server: local Git blob ab28a9b84e1eba2654618a3398af4172020c5adf; SHA256 d5ff41180e506a432e780a21849876ff3a9a71872bcb5ac75d93eaf5ec55475d.
The following is the exact archived source diff. It is a documented development revision and is not installed in the active review branch: the complete optional pinned model setup, dependencies and runtime resources would also be needed.

## Observed prior local development comparison (three synthetic non-sensitive sample queries)
| Query | sparse top result / score | dense top result / score |
|---|---|---|
| SQL MAX_PAGE_SIZE | stable-pagination-sql / 0.399900 | stable-pagination-sql / 0.817532 |
| Keep batches consistent in consecutive fetches | repository-authority / 0.000000 | stable-pagination-sql / 0.660203 |
| Prefer checked-out code over stale notes | repository-authority / 0.000000 | repository-authority / 0.633179 |

The values were extracted from the actual local MCP response archive, not recomputed or invented. Sparse and dense cosine values are not directly comparable as calibrated quality scores. The second query's rank improved on this development corpus. Earlier full local regression output recorded 18 passing tests, followed by 23 passing tests in the Dec17 re-verification; no authenticated agent, Docker run or complete holdout is represented. Before and after code provenance is inspectable below. No model weights, credentials or private session artifacts included.

```diff
diff --git a/mcp-servers/retrieval/server.py b/mcp-servers/retrieval/server.py
index e12d94c..ab28a9b 100644
--- a/mcp-servers/retrieval/server.py
+++ b/mcp-servers/retrieval/server.py
@@ -1,5 +1,7 @@
-import json, math, re
-from collections import Counter
+import hashlib
+import json
+import os
+from functools import lru_cache
 from pathlib import Path
 ALLOW=json.loads((Path(__file__).parent/"allow-list.json").read_text())
 ORDER=["public","internal","confidential"]
@@ -7,20 +9,75 @@ CORPUS=[
  {"id":"repository-authority","classification":"internal","text":"Repository state is authoritative when memory disagrees. Inspect current branch and verify prerequisites.","source":"memory/decision-001"},
  {"id":"stable-pagination-sql","classification":"internal","text":"Use deterministic ordering and MAX_PAGE_SIZE for stable pagination. SQL limit offset page size.","source":"lesson/stable-pagination"},
  {"id":"confidential-pagination-risk","classification":"confidential","text":"Confidential production risk details. Restricted pagination incident.","source":"restricted/risk"}]
-def tokens(t): return re.findall(r"[a-z0-9_]+",t.lower())
-def retrieve(role,query):
-    rule=ALLOW["retrieve"].get(role)
-    if not rule or not rule.get("granted"): raise PermissionError("authorization_denied")
-    ceiling=ORDER.index(rule["classification_ceiling"])
-    docs=[d for d in CORPUS if ORDER.index(d["classification"])<=ceiling]
-    # Sparse TF-IDF vector embeddings, cosine similarity; not neural embeddings.
-    counts=[Counter(tokens(d["text"])) for d in docs]
-    q=Counter(tokens(query))
-    vocab=set().union(*counts,q)
-    idf={w:math.log((1+len(docs))/(1+sum(w in c for c in counts)))+1 for w in vocab}
-    def vec(c): return {w:n*idf[w] for w,n in c.items()}
-    def sim(a,b):
-        den=math.sqrt(sum(v*v for v in a.values())*sum(v*v for v in b.values()))
-        return sum(v*b.get(w,0) for w,v in a.items())/den if den else 0
-    ranked=[dict(d,score=sim(vec(c),vec(q)),citation=d["source"]+"#chunk-1",method="tfidf-cosine") for d,c in zip(docs,counts)]
-    return sorted(ranked,key=lambda d:(-d["score"],d["id"]))[:3]
+ROOT = Path(__file__).resolve().parents[2]
+MODEL_ID = "BAAI/bge-small-en-v1.5"
+REVISION = "5c38ec7c405ec4b44b94cc5a9bb96e735b38267a"
+HASHES = {
+    "model.onnx": "828e1496d7fabb79cfa4dcd84fa38625c0d3d21da474a00f08db0f559940cf35",
+    "tokenizer.json": "d241a60d5e8f04cc1b2b3e9ef7a4921b27bf526d9f6050ab90f9267a1f9e5c66",
+}
+DIMENSIONS = 384
+QUERY_PREFIX = "Represent this sentence for searching relevant passages: "
+
+def checked_resource(directory, name):
+    candidate = directory / name
+    if not candidate.is_file():
+        raise RuntimeError(f"dense_model_missing: {name}; provision the pinned model before startup")
+    with candidate.open("rb") as handle:
+        digest = hashlib.file_digest(handle, "sha256").hexdigest()
+    if digest != HASHES[name]:
+        raise RuntimeError(f"dense_model_invalid: SHA-256 mismatch for {name}")
+    return candidate
+
+@lru_cache(maxsize=1)
+def load_encoder(directory):
+    model = checked_resource(directory, "model.onnx")
+    tokens = checked_resource(directory, "tokenizer.json")
+    try:
+        import onnxruntime as ort
+        from tokenizers import Tokenizer
+    except ImportError as exc:
+        raise RuntimeError("dense_dependency_missing: install pinned requirements") from exc
+    tokenizer = Tokenizer.from_file(str(tokens))
+    tokenizer.enable_truncation(max_length=128)
+    tokenizer.enable_padding(pad_id=tokenizer.token_to_id("[PAD]"), pad_token="[PAD]")
+    options = ort.SessionOptions()
+    options.intra_op_num_threads = 1
+    options.inter_op_num_threads = 1
+    return tokenizer, ort.InferenceSession(
+        str(model), sess_options=options, providers=["CPUExecutionProvider"])
+
+def encode(texts, directory):
+    tokenizer, model = load_encoder(directory)
+    import numpy as np
+    encoded = tokenizer.encode_batch(texts)
+    tensors = {
+        "input_ids": np.array([item.ids for item in encoded], dtype=np.int64),
+        "attention_mask": np.array([item.attention_mask for item in encoded], dtype=np.int64),
+        "token_type_ids": np.array([item.type_ids for item in encoded], dtype=np.int64),
+    }
+    inputs = {item.name: tensors[item.name] for item in model.get_inputs()}
+    hidden, = model.run(None, inputs)
+    if hidden.ndim != 3 or hidden.shape[0] != len(texts) or hidden.shape[2] != DIMENSIONS:
+        raise RuntimeError("dense_model_invalid: expected 384-dimensional hidden states")
+    vectors = hidden[:, 0, :]  # BGE uses the first token for sentence retrieval.
+    norms = np.linalg.norm(vectors, axis=1, keepdims=True)
+    if not np.isfinite(vectors).all() or (norms <= 0).any():
+        raise RuntimeError("dense_model_invalid: nonfinite or zero embedding")
+    return vectors / norms
+
+def retrieve(role, query):
+    rule = ALLOW["retrieve"].get(role)
+    if not rule or not rule.get("granted"):
+        raise PermissionError("authorization_denied")
+    ceiling = ORDER.index(rule["classification_ceiling"])
+    # Role filtering precedes embedding; forbidden documents are not inputs.
+    docs = [d for d in CORPUS if ORDER.index(d["classification"]) <= ceiling]
+    directory = Path(os.environ.get("CAPSTONE_BGE_MODEL_DIR", ROOT / ".capstone-model")).resolve()
+    vectors = encode([QUERY_PREFIX + query] + [d["text"] for d in docs], directory)
+    ranked = [
+        dict(doc, score=float(vector @ vectors[0]), citation=doc["source"] + "#chunk-1",
+             method="dense-bge-cosine", model=MODEL_ID, model_revision=REVISION, dimensions=DIMENSIONS)
+        for doc, vector in zip(docs, vectors[1:])
+    ]
+    return sorted(ranked, key=lambda d: (-d["score"], d["id"]))[:3]
```
