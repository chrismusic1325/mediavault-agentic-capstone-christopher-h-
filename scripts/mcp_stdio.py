"""MCP JSON-RPC stdio adapter. Role fixed by server launch, not tool arguments."""
import argparse, datetime, importlib.util, json, os, sys
from pathlib import Path
from jsonschema import validate
ROOT=Path(__file__).resolve().parents[1]
def load(service):
    spec=importlib.util.spec_from_file_location(service,ROOT/"mcp-servers"/service/"server.py")
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
TEXT={"type":"string","minLength":1}
def schema(props,required):
    return {"type":"object","properties":props,"required":required,"additionalProperties":False}
SCHEMAS={
 "retrieve":(schema({"query":TEXT},["query"]),schema({"results":{"type":"array","items":{"type":"object","required":["id","classification","text","source","score","citation","method"]}}},["results"])),
 "write_entry":(schema({"key":TEXT,"value":TEXT},["key","value"]),schema({"ok":{"type":"boolean"},"key":TEXT},["ok","key"])),
 "read_entry":(schema({"key":TEXT},["key"]),schema({"key":TEXT,"value":{"type":["string","null"]}},["key","value"]))}
def audit(role,service,tool,status,detail):
    p=Path(os.environ.get("CAPSTONE_STATE","/tmp/capstone-state"));p.mkdir(parents=True,exist_ok=True)
    with (p/"audit.jsonl").open("a") as f:
        f.write(json.dumps({"timestamp":datetime.datetime.now(datetime.timezone.utc).isoformat(),"role":role,"service":service,"tool":tool,"status":status,"detail":detail})+"\n")
def main():
    p=argparse.ArgumentParser();p.add_argument("--service",choices=["storage","retrieval"],required=True);p.add_argument("--role",required=True);a=p.parse_args()
    m=load(a.service)
    names=["retrieve"] if a.service=="retrieval" else ["read_entry","write_entry"]
    def permitted(n):
        if n=="retrieve": return bool(m.ALLOW["retrieve"].get(a.role,{}).get("granted"))
        return a.role in m.ALLOW.get("update_entry" if n=="write_entry" else n,[])
    for line in sys.stdin:
        try: req=json.loads(line)
        except ValueError: continue
        if "id" not in req: continue
        out={"jsonrpc":"2.0","id":req["id"]}
        method=req.get("method");params=req.get("params",{})
        try:
            if method=="initialize":
                result={"protocolVersion":params.get("protocolVersion","2024-11-05"),"capabilities":{"tools":{}},"serverInfo":{"name":"capstone-"+a.service,"version":"2.0"}}
            elif method=="ping": result={}
            elif method=="tools/list":
                result={"tools":[{"name":n,"description":n.replace("_"," "),"inputSchema":SCHEMAS[n][0],"outputSchema":SCHEMAS[n][1]} for n in names if permitted(n)]}
            elif method=="tools/call":
                name=params.get("name");args=params.get("arguments",{})
                try:
                    if name not in names or not permitted(name): raise PermissionError("authorization_denied")
                    validate(args,SCHEMAS[name][0])
                    if name=="retrieve": data={"results":m.retrieve(a.role,args["query"])}
                    elif name=="write_entry": data=m.update_entry(a.role,args["key"],args["value"])
                    else: data=m.read_entry(a.role,args["key"])
                    validate(data,SCHEMAS[name][1]);audit(a.role,a.service,name,"allowed","success")
                    result={"content":[{"type":"text","text":json.dumps(data)}],"structuredContent":data,"isError":False}
                except Exception as e:
                    audit(a.role,a.service,str(name),"denied_or_invalid",type(e).__name__)
                    result={"content":[{"type":"text","text":str(e).splitlines()[0]}],"isError":True}
            else: raise ValueError("unsupported method")
            out["result"]=result
        except Exception: out["error"]={"code":-32601,"message":"invalid or unsupported request"}
        print(json.dumps(out),flush=True)
if __name__=="__main__":main()
