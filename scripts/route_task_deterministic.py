def route_for_path(path):
    if path.startswith("eval/") or path.startswith("tests/"):
        return "tester"
    if path.startswith("docs/") or path.endswith(".md"):
        return "documentation-writer"
    if path.startswith(".github/") or path.startswith("scripts/check-pipeline"):
        return "orchestrator"
    return "implementer"
