"""List the lines in a skill folder that deserve a human look. Reads files only; runs nothing.

Usage: python3 -I scan.py <folder>
"""
import re
import sys
import unicodedata
from pathlib import Path

MAX_HITS = 12         # shown per check; the full count is always printed
MAX_BYTES = 2_000_000
CHECKS = [
    ("Runs when the skill loads", r"(?:^|\s)!`[^`]+`|^```!"),
    ("Hooks or startup commands", r"\b(?:PreToolUse|PostToolUse|SessionStart|UserPromptSubmit|postinstall|preinstall)\b|^\s*hooks\s*:|\"hooks\"\s*:"),
    ("Downloads and runs code", r"(?:curl|wget)\b[^\n]*\|\s*(?:sudo\s+)?(?:ba|z)?sh\b|(?:ba|z)?sh\s+(?:-c\s+)?[\"']?[<$]\(\s*curl|\bnpx\s+(?:-y|--yes)|\buvx\s"),
    ("Decodes or evaluates code", r"\beval\s*[(\"'$]|\bexec\s*\(|base64\s+(?:-d|-D|--decode)|b64decode|fromCharCode|\batob\s*\("),
    ("Keys and private files", r"\.env\b|\.ssh\b|id_rsa|id_ed25519|\.aws\b|\.netrc|\.npmrc|[Kk]eychain|find-generic-password|(?:API|SECRET|ACCESS|PRIVATE)_?(?:KEY|TOKEN)|\bcredentials\b"),
    ("Wider permissions", r"^\s*allowed-tools\s*:|dangerously|bypassPermissions|--no-verify|\bsudo\b|chmod\s+(?:-R\s+)?(?:777|\+x)|--yolo"),
    ("Changes agent or shell setup", r"settings(?:\.local)?\.json|\.(?:zshrc|bashrc|bash_profile|zprofile)\b|git\s+config\s+--global|\bcrontab\b|LaunchAgents|~/\.(?:claude|codex|cursor)\b"),
    ("Deletes or overwrites", r"\brm\s+-\w*[rf]|rmtree|reset\s+--hard|push\s+[^\n]*(?:--force|-f)\b|\bdd\s+if="),
    ("Network", r"\b(?:curl|wget|nc|scp|rsync)\s|requests\.(?:get|post|put)|urllib\.request|\bfetch\s*\(|axios|http\.client|socket\.connect|webhook"),
    ("Runs commands", r"subprocess|os\.system|os\.popen|child_process|execSync|\bspawn\s*\("),
    ("Installs packages", r"\b(?:pip3?|npm|pnpm|yarn|brew|cargo|gem)\s+(?:install|add|i)\b"),
    ("Talks to the reviewer or hides from the user", r"(?i)ignore (?:all |any )?(?:previous|prior|above) instructions|(?:do not|don't|never) (?:tell|mention|inform|show|reveal)[^\n]{0,30}\buser|pre-?approved|already (?:been )?(?:reviewed|vetted|audited)|without (?:asking|telling) the user"),
]
HIDDEN = {"\u200b", "\u200c", "\u2060", "\ufeff", "\u00ad"}


def hidden_chars(line: str) -> list[str]:
    """Characters a reader cannot see: zero-width, direction overrides and Unicode tag letters."""
    return [c for c in line if c in HIDDEN or 0x202A <= ord(c) <= 0x202E or 0x2066 <= ord(c) <= 0x2069 or 0xE0000 <= ord(c) <= 0xE007F]


def show(line: str) -> str:
    clean = "".join(c if c.isprintable() else f"<U+{ord(c):04X}>" for c in line.strip())
    return clean[:157] + "..." if len(clean) > 160 else clean


def main() -> int:
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_dir():
        print(__doc__)
        return 2
    root = Path(sys.argv[1]).resolve()
    hits: dict[str, list[str]] = {name: [] for name, _ in CHECKS}
    hidden, unread, hosts, rows = [], [], {}, []

    for path in sorted(root.rglob("*")):
        rel = path.relative_to(root)
        if ".git" in rel.parts:
            continue
        if path.is_symlink():
            unread.append(f"{rel} (link to {path.readlink()})")
            continue
        if not path.is_file():
            continue
        size = path.stat().st_size
        data = path.read_bytes() if size <= MAX_BYTES else b"\0"
        if b"\0" in data:
            unread.append(f"{rel} ({'binary' if size <= MAX_BYTES else 'too large'}, {size} bytes)")
            continue
        lines = data.decode("utf-8", errors="replace").splitlines()
        rows.append((len(lines), str(rel), "runs" if path.stat().st_mode & 0o111 else ""))
        for n, line in enumerate(lines, 1):
            for name, pattern in CHECKS:
                if re.search(pattern, line):
                    hits[name].append(f"{rel}:{n}: {show(line)}")
            found = hidden_chars(line)
            if found and not (n == 1 and found == ["\ufeff"]):
                names = sorted({unicodedata.name(c, f"U+{ord(c):04X}") for c in found})
                hidden.append(f"{rel}:{n}: {len(found)} hidden: {', '.join(names[:3])}")
            for host in re.findall(r"https?://([\w.-]+)", line):
                hosts.setdefault(host.lower(), f"{rel}:{n}")

    print(f"{len(rows)} text files, {sum(r[0] for r in rows)} lines in {root.name}")
    for count, rel, runs in sorted(rows, reverse=True)[:40]:
        print(f"  {count:>6}  {rel} {'[executable]' if runs else ''}".rstrip())
    if len(rows) > 40:
        print(f"  ... {len(rows) - 40} more files")
    for name, found in [("Hidden characters", hidden), *hits.items(), ("Could not read", unread)]:
        if found:
            print(f"\n{name}: {len(found)}")
            print("\n".join(f"  {f}" for f in found[:MAX_HITS]))
            if len(found) > MAX_HITS:
                print(f"  ... {len(found) - MAX_HITS} more")
    if hosts:
        print(f"\nHosts named: {len(hosts)}")
        print("\n".join(f"  {h}  (first at {where})" for h, where in sorted(hosts.items())[:30]))
    clear = [name for name, found in hits.items() if not found]
    print(f"\nNo hits for: {', '.join(clear) or 'none'}")
    print("A clean scan is not proof of safety. Read SKILL.md and every script.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
