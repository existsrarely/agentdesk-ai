# AgentDesk AI
Build AI agent workflows visually, run them locally, no API key needed for demo mode.
Inspired by viral AI-agent / visual workflow repos, built original and lightweight: zero dependencies, config respected, tests included, MIT license, no dead links.
## Run
```bash
python3 server.py
# open http://127.0.0.1:8765
```
Config in `config.json` is respected: app name, host, port, default workflow.
## Features
- Visual workflow builder (add nodes, connect order)
- Built-in agents: Planner, Hook Writer, Summarizer, Study Coach (DSA/C++)
- REST API: /api/health /api/agents /api/run /api/workflows
- Demo mode works offline; add your own LLM later via env, never commit keys
## Test
```bash
python3 -m unittest discover -s tests -v
```
MIT License.
