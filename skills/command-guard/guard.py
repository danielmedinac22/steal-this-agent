#!/usr/bin/env python3
"""PreToolUse hook for Claude Code and Codex. Blocks or questions destructive commands. Test it: python3 guard.py --test"""
import json, os, pathlib, re, shlex, sys

SAFE = re.compile(r"^(\./)?([\w.-]+/)*(node_modules|dist|build|\.next|\.cache|coverage|__pycache__)(/[^.].*)?/?$|^/(private/)?tmp/[^/*.]")
ROOTS = re.compile(r"^(/|~|\$\{?HOME\}?|/(etc|usr|bin|sbin|var|opt|lib|System|Library|Applications|Users|home|root)(/[^/]+)?)(/?\*?)$")
SQL = re.compile(r"\b(drop\s+(table|database|schema)|truncate\s+(table\s+)?\w|delete\s+from)\b", re.I)
CLOUD = re.compile(r"\b(kubectl\s+delete|terraform\s+destroy|docker\s+(system|volume)\s+(prune|rm)|(aws|gcloud|az)\s.*\b(delete|terminate|rb|rm)\b)")
RANK = {None: 0, "ask": 1, "deny": 2}

def split(command):
    """One list of words per simple command, honoring quotes."""
    lexer = shlex.shlex(command.replace("\n", " ; "), posix=True, punctuation_chars=";&|()")
    lexer.whitespace_split, lexer.commenters = True, ""
    parts, now = [], []
    for word in lexer:
        if word and set(word) <= set(";&|()"):
            parts.append(now); now = []
        else:
            now.append(word)
    return [p for p in parts + [now] if p]

def judge_words(words):
    while words and (words[0] in ("sudo", "command", "nohup", "time", "env", "xargs") or re.match(r"^\w+=", words[0])):
        words = words[1:]
    if not words:
        return None, ""
    name, rest = os.path.basename(words[0]), words[1:]
    if name in ("bash", "sh", "zsh") and "-c" in rest[:-1]:
        return judge(rest[rest.index("-c") + 1])
    flags = "".join(w[1:] for w in rest if re.match(r"^-[a-zA-Z]+$", w))
    if name == "rm" and ("r" in flags.lower() or "--recursive" in rest):
        targets = [w for w in rest if not w.startswith("-")]
        if any(ROOTS.match(os.path.normpath(t) if t.startswith("/") else t) for t in targets):
            return "deny", "This would delete the disk, the home folder or a system folder."
        if targets and all(SAFE.match(t) and ".." not in t for t in targets):
            return None, ""
        return "ask", "Recursive delete of: " + (", ".join(targets) or "unknown targets")
    if name == "git":
        text = " ".join(rest)
        if re.search(r"\bpush\b", text) and ("f" in flags or "--force" in rest or any(w.startswith("+") for w in rest)):
            if re.search(r"(^|[\s:+/])(main|master)\b", text):
                return "deny", "Force-push to the main branch rewrites everyone's history."
            return "ask", "Force-push rewrites history on that branch."
        if re.search(r"\breset\b.*--hard|\bclean\b", text) and ("--hard" in rest or "f" in flags or "--force" in rest):
            return "ask", "This throws away uncommitted work."
    if name.startswith("mkfs") or (name == "dd" and any(w.startswith("of=/dev/") for w in rest)):
        return "deny", "This wipes a disk."
    if name == "find" and ("-delete" in rest or re.search(r"-exec\s+rm\b", " ".join(rest))):
        return "ask", "find is about to delete every match."
    return None, ""

def judge(command):
    verdict, why = None, ""
    checks = [judge_words(p) for p in split(command)]
    if SQL.search(command) and re.search(r"\b(psql|mysql|sqlite3|supabase|bq|duckdb|mongosh?)\b", command):
        checks.append(("ask", "This SQL deletes data. Count the rows first."))
    if CLOUD.search(command):
        checks.append(("ask", "This deletes infrastructure."))
    own = pathlib.Path(os.environ.get("CLAUDE_PROJECT_DIR", ".")) / ".claude" / "guard-patterns.txt"
    if own.exists():
        for line in own.read_text(encoding="utf8").splitlines():
            if line.strip() and not line.startswith("#") and re.search(line.strip(), command):
                checks.append(("ask", "Matches your own pattern: " + line.strip()))
    for v, w in checks:
        if RANK[v] > RANK[verdict]:
            verdict, why = v, w
    return verdict, why

def main():
    try:
        verdict, why = judge(json.load(sys.stdin)["tool_input"]["command"])
    except Exception as error:
        verdict, why = "ask", f"The guard could not read this command ({error})."
    if verdict == "ask" and "--codex" in sys.argv:  # Codex hooks cannot ask yet, so block and explain.
        verdict, why = "deny", why + " Show the user the command and let them run it."
    if verdict:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": verdict, "permissionDecisionReason": "Command guard: " + why}}))

CASES = [
    ("rm -rf /", "deny"), ("sudo rm -rf ~", "deny"), ("rm -rf $HOME/", "deny"), ("cd /tmp && rm -fr /etc", "deny"),
    ("rm -rf /*", "deny"), ("bash -c 'rm -rf ~'", "deny"), ("git push --force origin main", "deny"), ("git push -f origin HEAD:master", "deny"),
    ("git push origin +main", "deny"), ("dd if=x.img of=/dev/disk2", "deny"), ("rm -r --force /tmp/../etc", "deny"),
    ("rm -rf src", "ask"), ("rm -rf dist src", "ask"), ("rm -rf node_modules/../src", "ask"), ("git reset --hard HEAD~3", "ask"), ("git clean -fd", "ask"),
    ("git push --force-with-lease=x -f origin my-branch", "ask"), ("psql -c 'DELETE FROM users'", "ask"), ("kubectl delete ns prod", "ask"),
    ("find . -name '*.md' -delete", "ask"), ("aws s3 rb s3://bucket", "ask"), ("echo 'unclosed", "ask"),
    ("rm -rf node_modules", None), ("rm -rf ./dist /tmp/work", None), ("rm notes.txt", None), ("git push origin main", None),
    ("grep -r 'rm -rf /' docs", None), ("echo \"drop table users\"", None), ("git commit -m 'reset --hard explained'", None), ("ls -la && npm test", None),
]

def test():
    bad = 0
    for command, expected in CASES:
        try:
            got = judge(command)[0]
        except Exception:
            got = "ask"
        if got != expected:
            bad += 1
            print(f"FAIL {command!r}: expected {expected}, got {got}")
    print(f"{len(CASES) - bad} of {len(CASES)} cases right")
    sys.exit(bool(bad))

test() if "--test" in sys.argv else main()
