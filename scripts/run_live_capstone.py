"""Opt-in authenticated representative run; no credential is stored. No merge or external writes."""
import argparse, json, os, shutil, subprocess, sys, tempfile, time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
    p=argparse.ArgumentParser();p.add_argument("--approve-planning",action="store_true");p.add_argument("--budget",type=float,default=1);args=p.parse_args()
    if not args.approve_planning or args.budget<=0: raise SystemExit("Human approval and positive budget required.")
    cli=shutil.which("claude") or shutil.which("claude.cmd")
    if not cli: raise SystemExit("Authenticated Claude Code required. No run generated.")
    out=ROOT/"evidence/live"/time.strftime("%Y%m%d-%H%M%S");out.mkdir(parents=True)
    state=out/"state";state.mkdir()
    records=[]
    context="Representative MediaVault pagination request: specify stable ordering, bounds and stale-memory conflict. Do not edit repository files; produce reviewable proposed changes only."
    for role in ["planner","implementer","reviewer","tester","orchestrator"]:
        if role=="implementer":
            if input("Approve the recorded planner proposal? Type APPROVE: ")!="APPROVE":raise SystemExit("Human stopped run.")
        config={"mcpServers":{s:{"command":sys.executable,"args":[str(ROOT/"scripts/mcp_stdio.py"),"--service",s,"--role",role],"env":{"CAPSTONE_STATE":str(state)}} for s in ["storage","retrieval"]}}
        path=out/(role+"-mcp.json");path.write_text(json.dumps(config))
        prompt=context+"\nRole: "+role+". Return evidence, status and unresolved risks. Planner and reviewer must retrieve through MCP; implementer must record one lesson through MCP. Prior results:\n"+json.dumps(records)[-24000:]
        cmd=[cli,"-p","--output-format","json","--max-turns","6","--max-budget-usd",str(args.budget/5),"--mcp-config",str(path),"--strict-mcp-config","--tools","Read,Grep,Glob","--allowedTools","mcp__retrieval__retrieve","mcp__storage__read_entry"]
        if role=="implementer": cmd += ["--allowedTools","mcp__storage__write_entry"]
        start=time.monotonic()
        try:
            r=subprocess.run(cmd,input=prompt,text=True,capture_output=True,encoding="utf-8",errors="replace",timeout=180,cwd=ROOT)
            (out/(role+".json")).write_text(r.stdout);(out/(role+".stderr.txt")).write_text(r.stderr)
            if r.returncode:raise RuntimeError("agent process failed")
            j=json.loads(r.stdout)
            if j.get("is_error") or not j.get("result"):raise RuntimeError("agent result missing")
            records.append({"role":role,"seconds":time.monotonic()-start,"cost_usd":j.get("total_cost_usd"),"usage":j.get("usage"),"result":j["result"]})
            (out/"run.json").write_text(json.dumps(records,indent=2))
        except Exception as e:
            (out/"failure.txt").write_text(role+": "+str(e));raise
    print("Recorded proposed workflow only; independent test execution, rubric judge, final human approval and audit review required:",out)
if __name__=="__main__":main()
