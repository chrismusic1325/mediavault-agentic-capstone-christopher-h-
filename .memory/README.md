# Persistent Memory Layout

- `decisions/` contains durable architectural decisions.
- `reflections/` contains run-review-fix-rerun lessons.
- Current repository state remains authoritative for what is actually implemented.
- Session context is temporary and should not silently overwrite durable decisions.
- Stale entries are marked or superseded instead of trusted indefinitely.
