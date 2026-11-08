"""End-to-end check for the synthetic fixtures.

Runs after the converters in CI: asserts each converter wrote at least one
markdown file and that the expected conversation text reached it. This is an
integration check on real converter output, not a unit test.

Usage: python fixtures/verify_output.py <converted-dir>
"""
import sys
from pathlib import Path

EXPECTED = {
    "codex": "reverses a list",
    "claude-code": "Fixture Claude Code session",
    "cursor": "cursor fixture prompt",
    "vscode-copilot": "copilot fixture prompt",
    "chatgpt/demo": "context manager",
    "claude/demo": "list comprehension",
    "gemini": "with statement",
    "warp": "fixture tool run",
}


def main(out_root):
    out_root = Path(out_root)
    failures = []
    for rel, needle in EXPECTED.items():
        files = sorted((out_root / rel).glob("*.md"))
        if not files:
            failures.append(f"{rel}: no markdown written")
            continue
        text = files[0].read_text(encoding="utf-8")
        if needle not in text:
            failures.append(f"{rel}: {needle!r} missing from {files[0].name}")
    if failures:
        print("FAIL")
        for failure in failures:
            print(" -", failure)
        return 1
    print(f"OK: {len(EXPECTED)} converter outputs verified")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "converted"))
