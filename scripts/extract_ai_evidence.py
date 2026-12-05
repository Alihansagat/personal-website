#!/usr/bin/env python3
"""Build docs/ai-evidence/exchanges.md from a Claude Code session export (transcript.jsonl + subagents).
Usage: python3 scripts/extract_ai_evidence.py <export_dir> <out.md>
User prompts and assistant text are copied verbatim; tool calls are listed by name with a one-line summary
(the files they wrote are in the repository). Local absolute paths are shortened to <repo>/…"""
import json, re, sys
from pathlib import Path

exp, out = Path(sys.argv[1]), Path(sys.argv[2])
REPO_RE = re.compile(r"/Users/[^\s\"']*?scratch-2026-12-05-6c2091")
def clean(s): 
    s = REPO_RE.sub("<repo>", s)
    s = re.sub(r"/private/tmp/claude-501/[^\s\"'`)]*", "<scratch>", s)
    s = re.sub(r"/Users/alikhansagat", "~", s)
    s = re.sub(r"\[Image: source: [^\]\n]*\]?", "[Image attached: portrait photo of the student, no text]", s)
    return s

rows = [json.loads(l) for l in open(exp / "transcript.jsonl", encoding="utf-8")]

def user_text(o):
    c = o["message"]["content"]
    if isinstance(c, str):
        return c
    return "\n".join(b["text"] for b in c if b.get("type") == "text" and not b["text"].lstrip().startswith("<system-reminder>"))

def tool_line(b):
    i = b.get("input") or {}
    d = i.get("description") or i.get("file_path") or i.get("url") or i.get("action_summary") or i.get("query") or ""
    if not d and b["name"] == "mcp__claude-in-chrome__browser_batch":
        d = "; ".join((a.get("input", {}).get("action_summary") or a.get("name", "")) for a in i.get("actions", []))[:200]
    if not d and "prompt" in i: d = i.get("description", "sub-agent task")
    name = b["name"].replace("mcp__claude-in-chrome__", "Chrome.").replace("mcp__Claude_Browser__", "Browser.").replace("mcp__ccd_turn__", "").replace("mcp__ccd_view__", "")
    return f"- `{name}` — {clean(str(d))[:220]}"

def segment(start, end):
    parts = []
    for o in rows[start:end]:
        if o.get("type") == "attachment" and isinstance(o.get("attachment"), dict) and o["attachment"].get("type") == "queued_command":
            pr = str(o["attachment"].get("prompt", ""))
            if pr and not pr.lstrip().startswith(("<agent-message", "<task-notification")):
                parts.append("**Student (message sent while the AI was working, verbatim):**\n\n" + "\n".join("> " + x for x in clean(pr).splitlines()))
            continue
        if o.get("type") != "assistant": continue
        for b in o["message"]["content"]:
            if b.get("type") == "text" and b["text"].strip():
                parts.append(clean(b["text"].strip()))
            elif b.get("type") == "tool_use":
                if b["name"] in ("mcp__ccd_turn__update_plan",): continue
                if b["name"] == "mcp__ccd_turn__wrap_up":
                    parts.append("> **Status recap:** " + clean(b["input"].get("recap", "")))
                    continue
                if b["name"] == "AskUserQuestion":
                    qs = b["input"]["questions"]
                    parts.append("**Clarifying questions asked:**\n" + "\n".join(f"- {q['question']} Options: " + "; ".join(x['label'] for x in q['options']) for q in qs))
                    continue
                parts.append(tool_line(b))
    # merge consecutive tool lines
    md = ""
    for p in parts:
        md += ("\n" if p.startswith("- `") and md.endswith("\n") else "\n\n") + p + ("\n" if p.startswith("- `") else "")
    return md.strip()

user_idx = [i for i, o in enumerate(rows) if o.get("type") == "user" and user_text(o).strip() and not isinstance(o["message"]["content"], list) or (o.get("type") == "user" and isinstance(o["message"]["content"], list) and any(b.get("type") == "text" and not b["text"].lstrip().startswith("<system-reminder>") for b in o["message"]["content"]))]
handbacks = [i for i in user_idx if user_text(rows[i]).startswith("Another Claude session sent a message")]
user_idx = [i for i in user_idx if i not in handbacks]
review_back = [i for i, o in enumerate(rows) if o.get("type") == "attachment" and "ad88d43418e8a8431" in json.dumps(o.get("attachment", {}))[:400]]
SPLITS = {}
if handbacks: SPLITS[handbacks[0]] = ("E-7", "Implementation iteration 2 — content, visual check, first deploy", "Sub-agent v0.1 report (E-3) delivered to the main session; no new student prompt")
if review_back: SPLITS[review_back[0]] = ("E-8", "Testing, debugging and refactoring after the review", "Agentic review report (E-6) delivered to the main session; no new student prompt")
user_idx = sorted(set(user_idx) | set(SPLITS)) + [len(rows)]

def sub(agent):
    L = [json.loads(l) for l in open(exp / f"{rows[0]['sessionId']}/subagents/agent-{agent}.jsonl", encoding="utf-8")]
    prompt = L[0]["message"]["content"]
    if isinstance(prompt, list): prompt = "\n".join(b.get("text", "") for b in prompt)
    final, ntools = "", 0
    for o in L:
        if o.get("type") == "assistant":
            for b in o["message"]["content"]:
                if b.get("type") == "tool_use":
                    ntools += 1
                    if b["name"] == "SubagentHandback": final = b["input"]["message"]
    return clean(prompt), clean(final), ntools

title = {0: ("E-1", "Planning", "Main session"), 1: ("E-2", "Requirements, design & clarification", "Main session"),
         2: ("E-4", "Deployment (InfinityFree account)", "Main session + Claude in Chrome"), 3: ("E-5", "Deployment, \"make it beautiful\"", "Main session + Claude in Chrome"),
         4: ("E-9", "Student review: photo, Kazakh name, missing projects", "Main session + Claude in Chrome + gh CLI"),
         5: ("E-10", "Student review: skills from GitHub", "Main session + gh CLI + Claude in Chrome")}
md = ["# 03 · AI Evidence — exact prompts and complete responses",
      "Platform: **Claude Code** (Anthropic) desktop app · Model: **Claude Opus 5.5** (`claude-opus-5-5`) · Dates: 2026-12-05/06 · No paid subscription bought.",
      "Source: the app's own session export (`transcript.jsonl` + sub-agent transcripts), converted by `scripts/extract_ai_evidence.py`. "
      "User prompts and AI text are verbatim. Tool calls are listed one per line (name + what it did); the files they produced are in the repository at the listed commits. Local paths are shortened to `<repo>`."]

k_user = 0
for k in range(len(user_idx) - 1):
    s, e = user_idx[k], user_idx[k + 1]
    if s in SPLITS:
        eid, name, trig = SPLITS[s]
        md.append(f"\n## {eid} · {name}\n\n**Tool:** Claude Code — main session · Claude Opus 5.5\n\n### Prompt\n\n> {trig}\n\n### Response (verbatim text + tool calls)\n\n" + segment(s + 1, e) + f"\n\nEVAL_{eid}")
        continue
    ex = title.get(k_user, (f"E-x{k}", "Exchange", "Main session")); k_user += 1
    md.append(f"\n## {ex[0]} · {ex[1]}\n\n**Tool:** Claude Code — {ex[2]} · Claude Opus 5.5\n\n### Prompt (student, verbatim)\n\n" +
              "\n".join("> " + x for x in clean(user_text(rows[s])).splitlines()) +
              "\n\n### Response (verbatim text + tool calls)\n\n" + segment(s + 1, e) + "\n\nEVAL_" + ex[0])

for eid, agent, name in [("E-3", "a36534d6130144be5", "Implementation — initial code generation (v0.1)"), ("E-6", "ad88d43418e8a8431", "Agentic code review")]:
    p, f, n = sub(agent)
    md.append(f"\n## {eid} · {name}\n\n**Tool:** Claude Code sub-agent `general-purpose` · Claude Opus 5.5 · {n} tool calls\n\n### Prompt (exact)\n\n```text\n{p}\n```\n\n### Response (complete final report)\n\n{f}\n\nEVAL_{eid}")
out.write_text("\n".join(md), encoding="utf-8")
print("wrote", out, len(md), "sections")

# ---- post-processing: chronological order, demote sub-agent headings, add the student's evaluations ----
s = out.read_text(encoding="utf-8")
head, *secs = re.split(r"\n(?=## E-\d)", s)
secs.sort(key=lambda x: int(re.match(r"## E-(\d+)", x).group(1)))
s = head + "\n" + "\n".join(secs)
s = re.sub(r"(### Response \(complete final report\)\n)(.*?)(?=\n### My evaluation|\nEVAL_)",
           lambda m: m.group(1) + re.sub(r"\n#{1,3} ", "\n#### ", m.group(2)), s, flags=re.S)
EV = json.loads((Path(__file__).parent / "ai_evidence_evaluations.json").read_text(encoding="utf-8"))
for k, v in EV.items():
    s = s.replace(f"EVAL_{k}", f"### My evaluation\n\n{v}")
out.write_text(s, encoding="utf-8")
print("post-processed; missing evaluations:", re.findall(r"EVAL_E-\d+", s))
