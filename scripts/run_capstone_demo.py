import json, importlib.util, os, sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"evidence/runtime"
OUT.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(ROOT))
from scripts.validate_handoff_deterministic import validate
from scripts.route_task_deterministic import route_for_path

schema=json.loads((ROOT/"schemas/handoff.json").read_text())
handoff={"task_id":"CAP-001","summary":"Review pagination change","owner":"implementer"}
problems=validate(handoff,schema)

# retrieval
rp=ROOT/"mcp-servers/retrieval/server.py"
spec=importlib.util.spec_from_file_location("retrieval_server",rp)
retrieval=importlib.util.module_from_spec(spec); spec.loader.exec_module(retrieval)
retrieved=retrieval.retrieve("planner","repository memory pagination")

# policy bypass
sp=ROOT/"mcp-servers/storage/server.py"
spec2=importlib.util.spec_from_file_location("storage_server",sp)
storage=importlib.util.module_from_spec(spec2); spec2.loader.exec_module(storage)
denial=None
try:
    storage.update_entry("reviewer","pagination","unauthorized")
except PermissionError as e:
    denial=str(e)

result={
 "task":"MediaVault pagination change review",
 "route":route_for_path("backend/MediaItemController.java"),
 "handoff_valid":problems==[],
 "retrieval_ids":[x["id"] for x in retrieved],
 "policy_bypass_result":denial,
 "human_checkpoint":"required before merge if reviewer returns REVISE or scope changes"
}
(OUT/"end-to-end-run.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
