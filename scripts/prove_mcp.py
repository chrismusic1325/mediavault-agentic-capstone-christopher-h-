import json, os, subprocess, sys, tempfile, time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def run(service,role,calls,state):
    requests=[{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"verification","version":"1"}}},{"jsonrpc":"2.0","method":"notifications/initialized"},{"jsonrpc":"2.0","id":2,"method":"tools/list"}]
    requests += [{"jsonrpc":"2.0","id":i+3,"method":"tools/call","params":{"name":name,"arguments":args}} for i,(name,args) in enumerate(calls)]
    start=time.perf_counter()
    p=subprocess.run([sys.executable,str(ROOT/"scripts/mcp_stdio.py"),"--service",service,"--role",role],input="\n".join(map(json.dumps,requests))+"\n",text=True,capture_output=True,check=True,timeout=30,env={**os.environ,"CAPSTONE_STATE":str(state)})
    responses=[json.loads(l) for l in p.stdout.splitlines()]
    return {"service":service,"role":role,"requests":requests,"responses":responses,"elapsed_ms":round((time.perf_counter()-start)*1000,3)}
def verify(state):
    a=run("retrieval","planner",[("retrieve",{"query":"repository memory pagination"}),("retrieve",{"query":"confidential production risk"}),("retrieve",{"query":"SQL MAX_PAGE_SIZE"}),("retrieve",{"query":"pagination","role":"orchestrator"})],state)
    b=run("retrieval","orchestrator",[("retrieve",{"query":"confidential production risk"})],state)
    c=run("storage","implementer",[("write_entry",{"key":"capstone-proof","value":"Repository is authoritative"})],state)
    d=run("storage","reviewer",[("read_entry",{"key":"capstone-proof"}),("write_entry",{"key":"capstone-proof","value":"unauthorized"})],state)
    e=run("storage","reviewer",[("read_entry",{"key":"capstone-proof"})],state)
    def result(x,i=2):return x["responses"][i]["result"]
    assert result(a)["structuredContent"]["results"][0]["id"]=="repository-authority"
    assert all(x["classification"]!="confidential" for x in result(a,3)["structuredContent"]["results"])
    assert result(a,4)["structuredContent"]["results"][0]["id"]=="stable-pagination-sql"
    assert result(a,5)["isError"]
    assert result(b)["structuredContent"]["results"][0]["id"]=="confidential-pagination-risk"
    assert result(c)["structuredContent"]["ok"]
    assert result(d)["structuredContent"]["value"]=="Repository is authoritative"
    assert result(d,3)["isError"]
    assert result(e)["structuredContent"]["value"]=="Repository is authoritative"
    return {"checks":9,"runs":[a,b,c,d,e],"audit":[json.loads(x) for x in (Path(state)/"audit.jsonl").read_text().splitlines()]}
if __name__=="__main__":
    with tempfile.TemporaryDirectory() as s:
        print(json.dumps(verify(s),indent=2))
