import json, os, sqlite3
from pathlib import Path
ALLOW=json.loads((Path(__file__).parent/"allow-list.json").read_text())
def authorize(role,operation):
    if role not in ALLOW.get(operation,[]): raise PermissionError(f"authorization_denied: {role} may not call {operation}")
def db():
    root=Path(os.environ.get("CAPSTONE_STATE","/tmp/capstone-state"))
    root.mkdir(parents=True,exist_ok=True)
    conn=sqlite3.connect(root/"entries.sqlite")
    conn.execute("CREATE TABLE IF NOT EXISTS entries (key TEXT PRIMARY KEY, value TEXT)")
    return conn
def update_entry(role,key,value):
    authorize(role,"update_entry")
    with db() as conn:
        conn.execute("INSERT INTO entries VALUES (?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",(key,value))
    return {"ok":True,"key":key}
def read_entry(role,key):
    authorize(role,"read_entry")
    with db() as conn:
        row=conn.execute("SELECT value FROM entries WHERE key=?",(key,)).fetchone()
    return {"key":key,"value":row[0] if row else None}
