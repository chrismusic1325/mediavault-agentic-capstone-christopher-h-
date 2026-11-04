import json
from pathlib import Path

def validate(document, schema):
    problems=[]
    for field in schema.get("required",[]):
        if field not in document or document[field] is None:
            problems.append(f"missing required field: {field}")
        elif isinstance(document[field], str) and document[field].strip()=="":
            problems.append(f"required field is empty: {field}")
    return problems

def validate_file(input_path, schema_path="schemas/handoff.json"):
    doc=json.loads(Path(input_path).read_text())
    schema=json.loads(Path(schema_path).read_text())
    return validate(doc,schema)
