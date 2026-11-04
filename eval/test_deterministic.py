import json
from scripts.validate_handoff_deterministic import validate
from scripts.route_task_deterministic import route_for_path

SCHEMA={"required":["task_id","summary","owner"]}

def test_valid_handoff():
    assert validate({"task_id":"T1","summary":"ok","owner":"implementer"},SCHEMA)==[]

def test_blank_required_field_rejected():
    problems=validate({"task_id":"T1","summary":"   ","owner":"implementer"},SCHEMA)
    assert "required field is empty: summary" in problems

def test_missing_required_field_rejected():
    problems=validate({"task_id":"T1","summary":"ok"},SCHEMA)
    assert "missing required field: owner" in problems

def test_router():
    assert route_for_path("eval/test_x.py")=="tester"
    assert route_for_path("docs/readme.md")=="documentation-writer"
    assert route_for_path("backend/Foo.java")=="implementer"
