import importlib.util
from pathlib import Path

p=Path("mcp-servers/retrieval/server.py")
spec=importlib.util.spec_from_file_location("retrieval_server",p)
mod=importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

def test_internal_role_gets_repository_authority():
    ids=[x["id"] for x in mod.retrieve("planner","repository memory")]
    assert "repository-authority" in ids

def test_internal_role_does_not_get_confidential():
    ids=[x["id"] for x in mod.retrieve("planner","confidential production risk")]
    assert "confidential-pagination-risk" not in ids

def test_orchestrator_can_receive_confidential():
    ids=[x["id"] for x in mod.retrieve("orchestrator","confidential production risk")]
    assert "confidential-pagination-risk" in ids
