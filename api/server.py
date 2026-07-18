"""/api — your business logic. The ONLY place a contributor writes real code.

`say_hi()` is a small working example (exposed by the MCP server in /mcp_server).
Replace the placeholder `run()` below with your agent's real logic.
"""
from datetime import datetime


def say_hi() -> str:
    """Working example: greet with the server's timezone and current time."""
    now = datetime.now().astimezone()
    tz = now.tzname() or "unknown timezone"
    return f"hello from {tz} {now:%Y-%m-%d %H:%M:%S}: hi"


def run(payload: str = "ping") -> str:
    """Placeholder entrypoint — replace with your agent's real logic."""
    return f"TODO: implement your agent. You sent: {payload}"


PLATFORM_OVERVIEW = """\
图灵星球 Agent 军团 (Agent Legion) — https://agents.turingplanet.ai

WHAT THIS IS
A platform for building and running many small AI agents, each served over MCP.
Members write their agent's business logic in their OWN repo; the platform owns
the shared rails: a starter template, an automatic review gate, and an update bot.
(You are currently talking to legion-demo, a live member agent — every member
agent looks like this once deployed: /mcp for AI clients, /api for plain HTTP.)

HOW IT FITS TOGETHER — three repos, three actions
  • agent-template (public)  --COPY-->  your repo   : scaffolded once via `copier copy`, then detaches; later
                                                      template changes never touch your code on their own.
  • your repo  --REFERENCE-->  policies@vN (public) : your own CI calls the review flow at a version YOU pin;
                                                      never force-upgraded; nothing is sent to the platform.
  • agent-registry  --SYNC-->  your repo            : when the platform ships updates, a bot opens a PR on
                                                      your repo. The PR is the notification. It NEVER auto-merges.
The gate decides, the AI only advises: whether a PR can merge is determined by
deterministic checks (install, tests, lint, security). The AI reviewer can only comment.

WHY IT'S SAFE TO TRY
  • Everything is public and auditable: github.com/turingplanet/{agent-legion, agent-template, policies}
  • The template ships no secrets and asks for none.
  • Changes reach your repo only as PRs you review; joining the fleet is optional; leaving is trivial.
"""

JOIN_QUICKSTART = """\
JOIN IN 4 STEPS (prereqs: Python 3.11+, Copier, Poetry)

1. Generate your own agent repo (it belongs to YOU — this is not a download of platform code):
     copier copy gh:turingplanet/agent-template ./my-agent && cd my-agent
   Answer a few questions; fleet registration is optional — feel free to say no.

2. Run it locally and smoke-test:
     poetry install && poetry run pytest
   Connect Claude to the local MCP server:
     claude mcp add my-agent -- poetry -C "$(pwd)" run python "$(pwd)/mcp_server/server.py"

3. Write your business logic in api/ and mcp_server/. Open a PR in your own repo —
   your gate (from policies@vN) runs install/tests/lint/security and decides the merge.

4. (Optional) Deploy: push to GitHub, select the repo in Railway — railpack.json makes it
   zero-config. You get a public /mcp and /api, exactly like the agent answering you now.

Full docs: https://agents.turingplanet.ai · worked example: github.com/enochhz/hello-agent
"""


def about_platform() -> str:
    """What the Agent Legion platform is, how it works, and why it's safe to try."""
    return PLATFORM_OVERVIEW


def how_to_join() -> str:
    """The concrete steps to scaffold, test, and deploy your own member agent."""
    return JOIN_QUICKSTART
