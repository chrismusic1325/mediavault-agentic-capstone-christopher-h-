import importlib.util, os
from pathlib import Path

def _load_storage(role):
    os.environ["AGENT_ROLE"]=role
    p=Path("mcp-servers/storage/server.py")
    spec=importlib.util.spec_from_file_location("storage_server",p)
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def test_reviewer_cannot_update_persistent_state():
    mod=_load_storage("reviewer")
    try:
        mod.update_entry("reviewer","pagination","forbidden")
    except PermissionError as e:
        assert "authorization_denied" in str(e)
    else:
        raise AssertionError("reviewer update should be denied")

def test_implementer_can_update():
    mod=_load_storage("implementer")
    assert mod.update_entry("implementer","pagination","approved")["ok"] is True
