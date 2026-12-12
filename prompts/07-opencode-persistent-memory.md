# Prompt: OpenCode Persistent Memory

Configure OpenCode to use this kit's persistent memory.

1. Set `instructions` in `opencode.json` to include AGENTS.md and selected docs.
2. Keep `memory/graph.json` as machine-readable memory.
3. Update state.json, progress-log.md, and graph nodes after each session.
4. Run `python scaffold.py validate --root .` before closing a session.
EOF
# noop