#!/usr/bin/env python3
"""Project Doc Blueprint scaffold CLI; Python standard library only."""
from pathlib import Path
import argparse, re, json, os, sys

ROOT = Path(__file__).resolve().parent
from datetime import date as _d
TODAY = _d.today().isoformat()
TEMPLATES = ROOT / "docs"
CORE = [
    "docs/core/instructions.md", "docs/core/project-intake.md",
    "docs/core/current-state.md", "docs/core/decisions.md",
    "docs/core/prd.md", "docs/core/selection-log.md",
    "docs/core/glossary.md", "docs/security/authorization-matrix.md"
]
OPTIONAL = [
    "docs/architecture/architecture.md", "docs/architecture/technology.md",
    "docs/design/design-system.md", "docs/design/design.md",
    "docs/product/research.md", "docs/product/idea.md",
    "docs/product/user-journeys.md", "docs/product/roadmap.md",
    "docs/engineering/testing.md", "docs/engineering/development.md",
    "docs/engineering/task-breakdown.md", "docs/engineering/known-issues.md",
    "docs/engineering/code-style.md", "docs/security/security.md",
    "docs/security/threat-model.md", "docs/security/secrets.md",
    "docs/security/security-checklist.md", "docs/web/seo.md",
    "docs/web/performance.md", "docs/web/analytics-privacy.md",
    "docs/operations/deployment.md", "docs/operations/monitoring.md",
    "docs/ai/agent-setup.md", "docs/ai/prompt-registry.md",
    "docs/ai/loop-contract.md", "docs/ai/workflow-graph.md",
    "docs/ai/graph-schema.md", "docs/ai/rea-integration.md",
]
TRIGGERS = {
    "ui": ["docs/design/design-system.md", "docs/design/design.md", "docs/product/user-journeys.md"],
    "site": ["docs/web/seo.md", "docs/web/performance.md"],
    "content": ["docs/product/idea.md"],
    "arch": ["docs/architecture/architecture.md"],
    "tech": ["docs/architecture/technology.md"],
    "db": ["docs/architecture/architecture.md"],
    "api": ["docs/architecture/architecture.md"],
    "auth": ["docs/security/security.md"],
    "sensitive": ["docs/security/security.md", "docs/security/threat-model.md", "docs/security/secrets.md", "docs/security/security-checklist.md"],
    "testing": ["docs/engineering/testing.md"],
    "devsetup": ["docs/engineering/development.md"],
    "deploy": ["docs/operations/deployment.md"],
    "monitoring": ["docs/operations/monitoring.md"],
    "plan": ["docs/engineering/task-breakdown.md"],
    "agentic": ["docs/ai/agent-setup.md", "docs/ai/prompt-registry.md", "docs/ai/loop-contract.md", "docs/ai/workflow-graph.md", "docs/ai/graph-schema.md"],
    "seo": ["docs/web/seo.md"],
    "analytics": ["docs/web/analytics-privacy.md"],
    "style": ["docs/engineering/code-style.md"],
    "known-issues": ["docs/engineering/known-issues.md"],
    "rea": ["docs/ai/rea-integration.md"],
    "graph": ["docs/ai/graph-schema.md"],
}
PRESETS = {
    "minimal": [],
    "web-app": ["ui", "arch", "tech", "devsetup", "testing", "deploy", "plan", "flows"],
    "api": ["arch", "tech", "db", "api", "auth", "sensitive", "devsetup", "testing", "deploy", "monitoring", "plan"],
    "site": ["ui", "arch", "tech", "devsetup", "testing", "deploy", "plan", "site", "seo", "analytics", "agentic", "graph"],
    "full": list(TRIGGERS.keys()),
    "all": list(TRIGGERS.keys()),
}

def slugify(name):
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return slug or "my-project"

def write_text(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")

def copy_template(rel, out, name):
    src = ROOT / rel
    if not src.exists():
        return False
    content = src.read_text(encoding="utf-8")
    content = content.replace("Project Name", name).replace("Project Doc Blueprint", name).replace("2026-10-21", TODAY)
    write_text(out / rel, content)
    return True

def readme(name, selected, out):
    lines = [
        f"# {name}", "",
        "Project overview: **Open** — replace this sentence with the evidence-backed project purpose.", "",
        "Status: Draft | Last updated: " + TODAY, "",
        "## Operating principle", "",
        "Analyze first. Decide second. Document third. Implement only when authorized.", "",
        "## Recommended reading order", "",
        "- `AGENTS.md`", "- `docs/core/instructions.md`", "- `docs/core/current-state.md`",
        "- `docs/core/decisions.md`", "- `docs/core/prd.md`", "- `docs/core/selection-log.md`",
        "", "## Documentation index", ""
    ]
    for rel in sorted(selected):
        title = Path(rel).stem.replace("-", " ").title()
        lines.append(f"- [`{rel}`]({rel}) — {title}.")
    lines += ["", "## Open questions", "", "- What is the confirmed purpose and target user?", "- Which requirements and design choices has the owner approved?",
              "", "## Validation", "", "Run `python scaffold.py validate --root .` from the starter-kit folder or copy the validator into this project.", ""]
    return "\n".join(lines)

def init_project(name, out, preset, triggers, also, force=False):
    if out.exists() and any(out.iterdir()) and not force:
        print("Refusing to overwrite non-empty directory: " + str(out))
        print("Use --force to overwrite, or choose a new --out path.")
        return False
    out.mkdir(parents=True, exist_ok=True)
    chosen = set(CORE)
    names = set(PRESETS.get(preset, []))
    names.update([x.strip() for x in triggers.split(",") if x.strip()])
    names.update([x.strip() for x in also.split(",") if x.strip()])
    unknown = []
    for t in names:
        if t in TRIGGERS:
            chosen.update(TRIGGERS[t])
        else:
            unknown.append(t)
    if preset == "all":
        chosen.update(OPTIONAL)
    # copy common docs from this kit
    for rel in chosen:
        if not copy_template(rel, out, name):
            write_text(out / rel, f"# Title: {name} — {Path(rel).stem.replace('-', ' ').title()}\n\nPurpose: Document this subject when relevant.\n\nStatus: Open\nLast updated: "+TODAY+"\n\nOpen — populate only after inspecting project evidence.\n")
    # Include universal adapter and prompts as portable references
    for rel in ["AGENTS.md", "CLAUDE.md", ".hermes.md", "prompts/00-project-prompt-generator.md",
                "prompts/01-build-master-prompt.md", "prompts/02-existing-project-audit.md",
                "prompts/04-adversarial-review.md", "prompts/05-session-handoff.md",
                "prompts/06-graph-engineering-memory.md", "playbooks/00-index.md",
                "playbooks/prompt-engineering.md", "playbooks/loop-engineering.md",
                "playbooks/graph-engineering.md", "playbooks/context-and-memory.md",
                "playbooks/research-protocol.md", "playbooks/evals-and-verification.md",
                "playbooks/site-building-standards.md", "playbooks/agent-compatibility.md",
                "references/skills-catalog.md", "opencode.json", "memory/state.json", "memory/progress-log.md", "memory/graph.json",
                "memory/lessons.md", "memory/open-questions.md", "memory/README.md", "prompts/07-opencode-persistent-memory.md", "docs/ai/graph-schema.md", "docs/ai/rea-integration.md", "adapters/README.md", "scaffold.py"]:
        src = ROOT / rel
        if src.exists():
            dest = out / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(src.read_bytes())
    state_path = out / "memory/state.json"
    if state_path.exists():
        try: st = json.loads(state_path.read_text(encoding="utf-8"))
        except Exception: st = {}
        st["project_name"] = name
        st["last_updated"] = TODAY
        if "schema_version" not in st: st["schema_version"] = "1.0"
        write_text(state_path, json.dumps(st, indent=2) + chr(10))
    write_text(out / "memory/progress-log.md", "# Progress Log" + chr(10) + chr(10) + "## " + TODAY + " - Project scaffolded" + chr(10) + chr(10) + "- Created project skeleton for " + name + "." + chr(10) + "- Status: Open; no project-specific facts confirmed yet." + chr(10))
    graph_path = out / "memory/graph.json"
    if not graph_path.exists():
        g = {"schema_version":"1.0","project":name,"updated_at":TODAY,"nodes":[{"id":"PROJ-001","type":"project","title":name,"status":"draft","summary":"Project root node. Replace with evidence-backed purpose.","refs":[],"owner":None,"created_at":TODAY,"updated_at":TODAY,"confidence":"low","tags":[]}],"edges":[]}
        write_text(graph_path, json.dumps(g, indent=2) + chr(10))
    if unknown:
        print("Warning: unknown triggers ignored: " + ", ".join(sorted(unknown)))
    write_text(out / "docs/core/selection-log.md",
        "# Title: Documentation Selection Log\n\nRecords why documents were included or omitted.\n\nStatus: Draft\nLast updated: "+TODAY+"\n\n"
        + "## Selected documents\n\n" + "\n".join(f"- **Required/Selected:** `{p}`" for p in sorted(chosen))
        + "\n\n## Omitted candidates\n\nCandidates not selected by the preset/triggers are omitted until a relevant trigger appears. Re-run scaffold selection or add a reasoned entry before creating them.\n")
    # README is deliberately written last.
    write_text(out / "README.md", readme(name, chosen, out))
    print(f"Created {out} with {len(chosen)} selected documentation files.")
    print("README.md generated last. Review all Open/Proposed items before implementation.")
    return True

def validate(root):
    root = Path(root).resolve()
    errors, warnings = [], []
    md_files = list(root.rglob("*.md"))
    for p in md_files:
        if any(part in {".git", "node_modules"} for part in p.parts):
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        if not text.startswith("#"):
            warnings.append(f"Missing Markdown title/header: {p.relative_to(root)}")
        if "Last updated:" not in text and p.name != "README.md" and "docs" in p.relative_to(root).parts:
            warnings.append(f"Missing Last updated header: {p.relative_to(root)}")
        for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path_part = target.split("#", 1)[0]
            if not path_part:
                continue
            dest = (p.parent / path_part).resolve()
            if not dest.exists():
                errors.append(f"Broken local link: {p.relative_to(root)} -> {target}")
        for pat in [r"AKIA[0-9A-Z]{16}", r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
                    r"(?i)(?:api[_-]?key|secret|password|token)\s*[:=]\s*['\"][^'\"]{12,}['\"]"]:
            if re.search(pat, text):
                warnings.append(f"Possible secret pattern in {p.relative_to(root)} (manual review required)")
    readme_path = root / "README.md"
    if readme_path.exists():
        readme_text = readme_path.read_text(encoding="utf-8", errors="replace")
        for p in md_files:
            if p.name == "README.md":
                continue
            rel = p.relative_to(root).as_posix()
            if "docs" in p.relative_to(root).parts and rel not in readme_text and p.name not in {"knowledge-graph.md","document-graph.md"}:
                warnings.append(f"Markdown file not indexed in README: {rel}")
    else:
        errors.append("README.md is missing")
    graph_path = root / "memory" / "graph.json"
    if graph_path.exists():
        try:
            g = json.loads(graph_path.read_text(encoding="utf-8"))
            ge, gw = validate_graph(g, root)
            errors.extend("[graph] " + e for e in ge)
            warnings.extend("[graph] " + w for w in gw)
        except Exception as e:
            errors.append("Invalid JSON in memory/graph.json: " + str(e))
    state_path = root / "memory" / "state.json"
    if state_path.exists():
        try:
            st = json.loads(state_path.read_text(encoding="utf-8"))
            for k in ("schema_version","project_name","status","last_updated"):
                if k not in st: warnings.append("memory/state.json missing field: " + k)
        except Exception as e:
            errors.append("Invalid JSON in memory/state.json: " + str(e))
    sel = root / "docs" / "core" / "selection-log.md"
    if sel.exists():
        stext = sel.read_text(encoding="utf-8", errors="replace")
        for m in __import__("re").findall(r"`([^`]+\.md)`", stext):
            if not (root / m).exists(): warnings.append("Selection log references missing file: " + m)
    for _p in root.rglob("*"):
        if _p.is_file() and _p.suffix in {".json",".py",".yaml",".yml",".toml",".env"} and not any(x in _p.parts for x in (".git","node_modules")):
            try: _txt = _p.read_text(encoding="utf-8", errors="replace")
            except Exception: _txt = ""
            for _pat, _label in [("AKIA[0-9A-Z]{16}","AWS access key id"),("-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----","private key block")]:
                if __import__("re").search(_pat, _txt): warnings.append("Possible secret pattern (" + _label + ") in " + str(_p.relative_to(root)) + " (manual review required)")
    print(f"Validation root: {root}")
    print(f"Markdown files checked: {len(md_files)}")
    print(f"Errors: {len(errors)} | Warnings: {len(warnings)}")
    for x in errors: print("ERROR:", x)
    for x in warnings: print("WARNING:", x)
    print("Note: this validator cannot verify factual truth, architecture accuracy, permission enforcement, or security.")
    return 1 if errors else 0

def graph(root):
    root = Path(root).resolve()
    md = sorted(root.rglob("*.md"))
    lines = ["```mermaid", "flowchart TD"]
    ids = {}
    for i, p in enumerate(md):
        rel = p.relative_to(root).as_posix()
        node = f"N{i}"
        ids[rel] = node
        label = rel.replace("/", " / ").replace(".", "_")
        lines.append(f'  {node}["{label}"]')
    for p in md:
        rel = p.relative_to(root).as_posix()
        text = p.read_text(encoding="utf-8", errors="replace")
        for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
            if target.startswith(("http://", "https://", "mailto:", "#")): continue
            target_path = (p.parent / target.split("#",1)[0]).resolve()
            try: target_rel = target_path.relative_to(root).as_posix()
            except ValueError: continue
            if target_rel in ids:
                lines.append(f"  {ids[rel]} --> {ids[target_rel]}")
    lines.append("```")
    out = root / "docs/core/document-graph.md"
    write_text(out, "# Title: Documentation Link Graph\n\nShows local Markdown links found by the scaffold tool.\n\nStatus: Draft\nLast updated: "+TODAY+"\n\n" + "\n".join(lines) + "\n")
    print(f"Wrote {out}")

NODE_TYPES = {'project','requirement','evidence','decision','task','component','file','test','risk','question','memory','release'}
EDGE_TYPES = {'depends_on','supports','contradicts','implements','verifies','mitigates','blocks','supersedes','informs','derived_from','flows_to','owns'}
NODE_STATUSES = {'project':{'draft','active','archived'},'requirement':{'proposed','confirmed','deferred','rejected'},'evidence':{'captured','verified','disputed','stale'},'decision':{'proposed','accepted','rejected','superseded'},'task':{'open','in_progress','done','blocked','cancelled'},'component':{'proposed','accepted','deprecated'},'file':{'tracked','missing','removed'},'test':{'planned','passing','failing','not_run'},'risk':{'open','mitigated','accepted','closed'},'question':{'open','answered','deferred'},'memory':{'captured','validated','applied','stale'},'release':{'planned','released','rolled_back'}}
ID_RE = None
import re as _re
ID_RE = _re.compile(r'^[A-Z]{2,8}-[0-9]{3,}$')

def validate_graph(g, root):
    import json as _j
    errors, warnings = [], []
    root = __import__('pathlib').Path(root).resolve()
    if not isinstance(g, dict):
        return ['graph must be a JSON object'], []
    for k in ('schema_version','project','updated_at','nodes','edges'):
        if k not in g: errors.append('missing top-level field: '+k)
    nodes = g.get('nodes', []); edges = g.get('edges', [])
    if not isinstance(nodes, list): errors.append('nodes must be a list'); nodes=[]
    if not isinstance(edges, list): errors.append('edges must be a list'); edges=[]
    ids = {}
    for n in nodes:
        if not isinstance(n, dict): errors.append('node must be an object'); continue
        nid = n.get('id')
        if not nid or not isinstance(nid, str): errors.append('node missing id'); continue
        if nid in ids: errors.append('duplicate node id: '+nid); continue
        ntype = n.get('type')
        if ntype not in NODE_TYPES: errors.append('unknown node type for '+nid+': '+str(ntype))
        elif n.get('status') not in NODE_STATUSES.get(ntype, set()): errors.append('invalid status for '+nid+': '+str(n.get('status')))
        if not n.get('title'): errors.append('node missing title: '+nid)
        if not ID_RE.match(nid): warnings.append('node id does not match ID pattern: '+nid)
        ids[nid] = n
        if ntype == 'evidence' and not n.get('source'): warnings.append('evidence node missing source: '+nid)
        if ntype == 'decision' and n.get('status') == 'accepted':
            if not n.get('approved_by') or not n.get('approved_at'): errors.append('accepted decision missing approved_by/approved_at: '+nid)
        for v in n.values():
            if isinstance(v, str):
                for pat in ('AKIA[0-9A-Z]{16}',): 
                    if _re.search(pat, v): warnings.append('possible secret pattern in node '+nid)
    seen = set()
    for e in edges:
        if not isinstance(e, dict): errors.append('edge must be an object'); continue
        f = e.get('from'); t = e.get('to'); et = e.get('type')
        if f not in ids: errors.append('edge from unknown node: '+str(f))
        if t not in ids: errors.append('edge to unknown node: '+str(t))
        if et not in EDGE_TYPES: errors.append('unknown edge type: '+str(et))
        key = (f, et, t)
        if key in seen: warnings.append('duplicate edge: '+str(f)+' -'+str(et)+'-> '+str(t))
        seen.add(key)
    # cycles in depends_on
    adj = {nid: [] for nid in ids}
    for e in edges:
        if e.get('type') == 'depends_on' and e.get('from') in ids and e.get('to') in ids:
            adj[e['from']].append(e['to'])
    color = {nid: 0 for nid in ids}
    cycles = []
    def dfs(u):
        color[u] = 1
        for v in adj.get(u, []):
            if color.get(v) == 1: cycles.append((u, v))
            elif color.get(v) == 0: dfs(v)
        color[u] = 2
    for nid in ids:
        if color[nid] == 0: dfs(nid)
    for u, v in cycles: errors.append('dependency cycle detected: '+u+' -> '+v)
    # orphans
    connected = set()
    for e in edges:
        connected.add(e.get('from')); connected.add(e.get('to'))
    for nid, n in ids.items():
        if nid not in connected and n.get('type') in {'requirement','decision','risk','task','question'}:
            warnings.append('orphan node (no edges): '+nid)
    # confirmed requirements without verification
    for nid, n in ids.items():
        if n.get('type') == 'requirement' and n.get('status') == 'confirmed':
            has = any(e.get('from')==nid and e.get('type') in {'verifies','implements'} for e in edges) or any(e.get('to')==nid and e.get('type')=='verifies' for e in edges)
            if not has: warnings.append('confirmed requirement without verification link: '+nid)
    # high risks without mitigation
    for nid, n in ids.items():
        if n.get('type') == 'risk' and n.get('severity') in {'high','critical'}:
            if not any(e.get('from')==nid and e.get('type')=='mitigates' for e in edges):
                warnings.append('high/critical risk without mitigation edge: '+nid)
    # file refs
    for n in nodes:
        if not isinstance(n, dict): continue
        for fr in (n.get('file_refs') or []):
            if isinstance(fr, str) and not (root / fr).exists():
                warnings.append('file_ref not found for '+str(n.get('id'))+': '+fr)
    # duplicate titles
    seen_t = set()
    for n in nodes:
        if not isinstance(n, dict): continue
        key = (n.get('type'), n.get('title'))
        if key in seen_t: warnings.append('duplicate title among '+str(n.get('type'))+': '+str(n.get('title')))
        seen_t.add(key)
    return errors, warnings


def graph_init(root):
    root = Path(root).resolve()
    out = root / "memory/graph.json"
    if out.exists():
        print("graph.json already exists: " + str(out))
        return
    name = root.name
    sp = root / "memory/state.json"
    if sp.exists():
        try: name = json.loads(sp.read_text()).get("project_name", name)
        except Exception: pass
    g = {"schema_version": "1.0", "project": name, "updated_at": TODAY, "nodes": [{"id": "PROJ-001", "type": "project", "title": name, "status": "draft", "summary": "Project root node.", "refs": [], "owner": None, "created_at": TODAY, "updated_at": TODAY, "confidence": "low", "tags": []}], "edges": []}
    write_text(out, json.dumps(g, indent=2) + chr(10))
    print("Wrote " + str(out))

def graph_validate(root):
    root = Path(root).resolve()
    gp = root / "memory/graph.json"
    if not gp.exists():
        print("No memory/graph.json found.")
        return 1
    try: g = json.loads(gp.read_text(encoding="utf-8"))
    except Exception as e:
        print("ERROR: invalid JSON: " + str(e)); return 1
    errors, warnings = validate_graph(g, root)
    print("Graph validation root: " + str(root))
    print("Nodes: " + str(len(g.get("nodes",[]))) + " | Edges: " + str(len(g.get("edges",[]))))
    print("Errors: " + str(len(errors)) + " | Warnings: " + str(len(warnings)))
    for x in errors: print("ERROR: " + x)
    for x in warnings: print("WARNING: " + x)
    return 1 if errors else 0

def graph_render(root):
    root = Path(root).resolve()
    gp = root / "memory/graph.json"
    if not gp.exists():
        print("No memory/graph.json found.")
        return
    g = json.loads(gp.read_text(encoding="utf-8"))
    errors, warnings = validate_graph(g, root)
    if errors:
        print("Graph has errors; render aborted.")
        for e in errors: print("ERROR: " + e)
        return
    nodes = g.get("nodes", [])
    edges = g.get("edges", [])
    out_lines = ["# Title: Project Knowledge Graph", "", "Generated from memory/graph.json.", ""]
    for n in nodes:
        out_lines.append("- " + n["id"] + " (" + n["type"] + "): " + n["title"])
    out_lines.append("")
    out_lines.append("Edges:")
    for e in edges:
        out_lines.append("- " + e["from"] + " -" + e["type"] + "-> " + e["to"])
    out = root / "docs/core/knowledge-graph.md"
    write_text(out, chr(10).join(out_lines) + chr(10))
    print("Wrote " + str(out))
    for w in warnings: print("WARNING: " + w)


NODE_TYPES = {'project','requirement','evidence','decision','task','component','file','test','risk','question','memory','release'}
EDGE_TYPES = {'depends_on','supports','contradicts','implements','verifies','mitigates','blocks','supersedes','informs','derived_from','flows_to','owns'}
NODE_STATUSES = {'project':{'draft','active','archived'},'requirement':{'proposed','confirmed','deferred','rejected'},'evidence':{'captured','verified','disputed','stale'},'decision':{'proposed','accepted','rejected','superseded'},'task':{'open','in_progress','done','blocked','cancelled'},'component':{'proposed','accepted','deprecated'},'file':{'tracked','missing','removed'},'test':{'planned','passing','failing','not_run'},'risk':{'open','mitigated','accepted','closed'},'question':{'open','answered','deferred'},'memory':{'captured','validated','applied','stale'},'release':{'planned','released','rolled_back'}}
ID_RE = None
import re as _re
ID_RE = _re.compile(r'^[A-Z]{2,8}-[0-9]{3,}$')

def validate_graph(g, root):
    import json as _j
    errors, warnings = [], []
    root = __import__('pathlib').Path(root).resolve()
    if not isinstance(g, dict):
        return ['graph must be a JSON object'], []
    for k in ('schema_version','project','updated_at','nodes','edges'):
        if k not in g: errors.append('missing top-level field: '+k)
    nodes = g.get('nodes', []); edges = g.get('edges', [])
    if not isinstance(nodes, list): errors.append('nodes must be a list'); nodes=[]
    if not isinstance(edges, list): errors.append('edges must be a list'); edges=[]
    ids = {}
    for n in nodes:
        if not isinstance(n, dict): errors.append('node must be an object'); continue
        nid = n.get('id')
        if not nid or not isinstance(nid, str): errors.append('node missing id'); continue
        if nid in ids: errors.append('duplicate node id: '+nid); continue
        ntype = n.get('type')
        if ntype not in NODE_TYPES: errors.append('unknown node type for '+nid+': '+str(ntype))
        elif n.get('status') not in NODE_STATUSES.get(ntype, set()): errors.append('invalid status for '+nid+': '+str(n.get('status')))
        if not n.get('title'): errors.append('node missing title: '+nid)
        if not ID_RE.match(nid): warnings.append('node id does not match ID pattern: '+nid)
        ids[nid] = n
        if ntype == 'evidence' and not n.get('source'): warnings.append('evidence node missing source: '+nid)
        if ntype == 'decision' and n.get('status') == 'accepted':
            if not n.get('approved_by') or not n.get('approved_at'): errors.append('accepted decision missing approved_by/approved_at: '+nid)
        for v in n.values():
            if isinstance(v, str):
                for pat in ('AKIA[0-9A-Z]{16}',): 
                    if _re.search(pat, v): warnings.append('possible secret pattern in node '+nid)
    seen = set()
    for e in edges:
        if not isinstance(e, dict): errors.append('edge must be an object'); continue
        f = e.get('from'); t = e.get('to'); et = e.get('type')
        if f not in ids: errors.append('edge from unknown node: '+str(f))
        if t not in ids: errors.append('edge to unknown node: '+str(t))
        if et not in EDGE_TYPES: errors.append('unknown edge type: '+str(et))
        key = (f, et, t)
        if key in seen: warnings.append('duplicate edge: '+str(f)+' -'+str(et)+'-> '+str(t))
        seen.add(key)
    # cycles in depends_on
    adj = {nid: [] for nid in ids}
    for e in edges:
        if e.get('type') == 'depends_on' and e.get('from') in ids and e.get('to') in ids:
            adj[e['from']].append(e['to'])
    color = {nid: 0 for nid in ids}
    cycles = []
    def dfs(u):
        color[u] = 1
        for v in adj.get(u, []):
            if color.get(v) == 1: cycles.append((u, v))
            elif color.get(v) == 0: dfs(v)
        color[u] = 2
    for nid in ids:
        if color[nid] == 0: dfs(nid)
    for u, v in cycles: errors.append('dependency cycle detected: '+u+' -> '+v)
    # orphans
    connected = set()
    for e in edges:
        connected.add(e.get('from')); connected.add(e.get('to'))
    for nid, n in ids.items():
        if nid not in connected and n.get('type') in {'requirement','decision','risk','task','question'}:
            warnings.append('orphan node (no edges): '+nid)
    # confirmed requirements without verification
    for nid, n in ids.items():
        if n.get('type') == 'requirement' and n.get('status') == 'confirmed':
            has = any(e.get('from')==nid and e.get('type') in {'verifies','implements'} for e in edges) or any(e.get('to')==nid and e.get('type')=='verifies' for e in edges)
            if not has: warnings.append('confirmed requirement without verification link: '+nid)
    # high risks without mitigation
    for nid, n in ids.items():
        if n.get('type') == 'risk' and n.get('severity') in {'high','critical'}:
            if not any(e.get('from')==nid and e.get('type')=='mitigates' for e in edges):
                warnings.append('high/critical risk without mitigation edge: '+nid)
    # file refs
    for n in nodes:
        if not isinstance(n, dict): continue
        for fr in (n.get('file_refs') or []):
            if isinstance(fr, str) and not (root / fr).exists():
                warnings.append('file_ref not found for '+str(n.get('id'))+': '+fr)
    # duplicate titles
    seen_t = set()
    for n in nodes:
        if not isinstance(n, dict): continue
        key = (n.get('type'), n.get('title'))
        if key in seen_t: warnings.append('duplicate title among '+str(n.get('type'))+': '+str(n.get('title')))
        seen_t.add(key)
    return errors, warnings


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("new"); p.add_argument("name"); p.add_argument("--out", default=None); p.add_argument("--preset", default="site", choices=list(PRESETS)); p.add_argument("--triggers", default=""); p.add_argument("--also", default=""); p.add_argument("--force", action="store_true")
    p = sub.add_parser("init"); p.add_argument("--name", required=True); p.add_argument("--preset", choices=PRESETS, default="site")
    p.add_argument("--out", required=True); p.add_argument("--triggers", default=""); p.add_argument("--also", default=""); p.add_argument("--force", action="store_true")
    p = sub.add_parser("validate"); p.add_argument("--root", default=".")
    p = sub.add_parser("readme"); p.add_argument("--root", default=".")
    p = sub.add_parser("graph"); p.add_argument("action", nargs="?", default="links", choices=["links","init","validate","render"]); p.add_argument("--root", default=".")
    p = sub.add_parser("memory"); p.add_argument("action", nargs="?", default="validate", choices=["validate"]); p.add_argument("--root", default=".")
    args = ap.parse_args()
    if args.cmd == "new":
        out = Path(args.out).resolve() if args.out else Path.cwd() / slugify(args.name)
        if not init_project(args.name, out, args.preset, args.triggers, args.also, args.force): sys.exit(1)
        bp = ROOT / "prompts/00-project-prompt-generator.md"
        if bp.exists():
            write_text(out / "BUILD-PROMPT.md", bp.read_text(encoding="utf-8").replace("[PROJECT NAME]", args.name))
            print("Added BUILD-PROMPT.md starter prompt.")
    elif args.cmd == "init":
        if not init_project(args.name, Path(args.out).resolve(), args.preset, args.triggers, args.also, args.force): sys.exit(1)
    elif args.cmd == "validate":
        sys.exit(validate(args.root))
    elif args.cmd == "readme":
        root = Path(args.root).resolve()
        selected = {p.relative_to(root).as_posix() for p in root.rglob("*.md") if p.name != "README.md"}
        write_text(root / "README.md", readme(root.name, selected, root))
        print("README.md refreshed last.")
    elif args.cmd == "graph":
        if args.action == "init": graph_init(args.root)
        elif args.action == "validate": sys.exit(graph_validate(args.root))
        elif args.action == "render": graph_render(args.root)
        else: graph(args.root)
    elif args.cmd == "memory":
        sys.exit(validate(args.root))
if __name__ == "__main__":
    main()
