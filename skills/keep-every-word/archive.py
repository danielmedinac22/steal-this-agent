#!/usr/bin/env python3
"""Claude Code hook: save the whole conversation as readable text."""
import json, os, sys, datetime, pathlib

def text_of(content):
    if isinstance(content, str):
        return content
    return "\n".join(b.get("text", "") for b in content or [] if isinstance(b, dict) and b.get("type") == "text")

def main():
    data = json.load(sys.stdin)
    source = pathlib.Path(data["transcript_path"]).expanduser()
    root = pathlib.Path(os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or ".")
    folder = root / ".agent" / "transcripts"
    folder.mkdir(parents=True, exist_ok=True)
    out, day = [], None
    for line in source.read_text(encoding="utf8", errors="replace").splitlines():
        try:
            row = json.loads(line)
        except ValueError:
            continue
        if row.get("type") not in ("user", "assistant"):
            continue
        text = text_of((row.get("message") or {}).get("content")).strip()
        if text:
            when = row.get("timestamp", "")
            day = day or when[:10]
            out.append(f"## {row['type']} {when[:16]}\n\n{text}\n")
    if out:
        day = day or datetime.date.today().isoformat()
        # Same session, same file: each save replaces the shorter one.
        (folder / f"{day}-{data.get('session_id', 'session')[:8]}.md").write_text("\n".join(out), encoding="utf8")

try:
    main()
except Exception as error:  # Saving must never block the session.
    print(f"keep-every-word: not saved ({error})", file=sys.stderr)
