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

## Feedback welcome
Try it, open an issue with what worked or broke, or suggest one improvement. Honest feedback is more useful than a star — but a star helps other people find it.

## More projects
- [Ask First — safe shopping agent](https://github.com/existsrarely/safe-shop-agent) — compares sample listings and stops for approval before any payment step (demo only, no payment code).
- [AgentDesk AI](https://github.com/existsrarely/agentdesk-ai) — visual AI-agent workflow builder that runs locally, demo mode needs no API key.
- [Delivia](https://github.com/existsrarely/Delivia) — route-matched food delivery prototype for highway travellers, hand-off only at safe pull-over points (SIH 2026, Team VisionX).
- [Student Agent Skills](https://github.com/existsrarely/student-agent-skills) — five plain-text agent skills for students: DSA tutor, notes maker, resume checker, LinkedIn post and GitHub README writers (MIT).
