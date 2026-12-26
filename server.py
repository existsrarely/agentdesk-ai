import json,os
from http.server import BaseHTTPRequestHandler,HTTPServer
from pathlib import Path
ROOT=Path(__file__).parent
def load_config():
    cfg={"app_name":"AgentDesk AI","host":"127.0.0.1","port":8765,"default_workflow":["planner"]}
    p=ROOT/"config.json"
    if p.exists(): cfg.update(json.loads(p.read_text()))
    cfg["port"]=int(os.getenv("PORT",cfg["port"])); return cfg
AGENTS={
 "planner":lambda t:f"Plan for {t}: 1 Define goal 2 Break into 3 steps 3 Do first step today 4 Review",
 "hooks":lambda t:f"Hooks for {t}: Stop scrolling | 3 mistakes | POV it finally works",
 "summarizer":lambda t:"Summary: "+" ".join(t.split()[:20]),
 "study":lambda t:f"Study {t}: concept, example, 5 practice questions, revise tomorrow",
}
def run_workflow(text,steps):
    text=(text or "your goal").strip() or "your goal"; out=[]
    for s in steps:
        if s not in AGENTS: raise ValueError(f"unknown agent: {s}")
        out.append({"agent":s,"output":AGENTS[s](text)})
    return out
class H(BaseHTTPRequestHandler):
    def send_json(self,obj,code=200):
        b=json.dumps(obj).encode();self.send_response(code);self.send_header("Content-Type","application/json");self.send_header("Content-Length",str(len(b)));self.end_headers();self.wfile.write(b)
    def do_GET(self):
        cfg=load_config()
        if self.path=="/api/health": return self.send_json({"ok":True,"app":cfg["app_name"]})
        if self.path=="/api/agents": return self.send_json({"agents":list(AGENTS)})
        if self.path in ["/","/index.html"]:
            b=(ROOT/"public/index.html").read_bytes();self.send_response(200);self.send_header("Content-Type","text/html");self.send_header("Content-Length",str(len(b)));self.end_headers();self.wfile.write(b);return
        self.send_json({"error":"not found"},404)
    def do_POST(self):
        if self.path!="/api/run": return self.send_json({"error":"not found"},404)
        try:
            data=json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))) or b"{}")
            steps=data.get("steps") or load_config()["default_workflow"]
            self.send_json({"results":run_workflow(data.get("text",""),steps)})
        except Exception as e: self.send_json({"error":str(e)},400)
    def log_message(self,*a): pass
if __name__=="__main__":
    cfg=load_config();print(cfg["app_name"],cfg["host"],cfg["port"]);HTTPServer((cfg["host"],cfg["port"]),H).serve_forever()
