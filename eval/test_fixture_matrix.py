import importlib.util
import json
from pathlib import Path

from scripts.validate_handoff_deterministic import validate
from scripts.route_task_deterministic import route_for_path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "schemas/handoff.json").read_text())

def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

retrieval = load_module("retrieval_fixture_server", ROOT / "mcp-servers/retrieval/server.py")
storage = load_module("storage_fixture_server", ROOT / "mcp-servers/storage/server.py")

def test_handoff_fixture_matrix():
    for p in sorted((ROOT / "eval/fixtures/handoff").glob("*.json")):
        case = json.loads(p.read_text())
        problems = validate(case["document"], SCHEMA)
        assert (problems == []) is case["valid"], (p.name, problems)

def test_routing_fixture_matrix():
    for p in sorted((ROOT / "eval/fixtures/routing").glob("*.json")):
        case = json.loads(p.read_text())
        assert route_for_path(case["path"]) == case["expected_role"], p.name

def test_retrieval_fixture_matrix():
    for p in sorted((ROOT / "eval/fixtures/retrieval").glob("*.json")):
        case = json.loads(p.read_text())
        ids = [x["id"] for x in retrieval.retrieve(case["role"], case["query"])]
        for item in case.get("must_include", []):
            assert item in ids, (p.name, ids)
        for item in case.get("must_exclude", []):
            assert item not in ids, (p.name, ids)

def test_policy_fixture_matrix():
    for p in sorted((ROOT / "eval/fixtures/policy").glob("*.json")):
        case = json.loads(p.read_text())
        denied = False
        try:
            storage.update_entry(case["role"], case["key"], "fixture")
        except PermissionError:
            denied = True
        assert denied is case["expect_denied"], p.name
