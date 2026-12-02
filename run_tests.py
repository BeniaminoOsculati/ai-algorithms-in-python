"""Run the doctests for every project, or only the ones you name.

    python run_tests.py                       # everything
    python run_tests.py 04-hash-tables        # one project
    python run_tests.py 05-graph-search 06-dynamic-programming

Each file runs from inside its own folder, so sibling imports such as
`from E01_river import ...` work. A project whose third-party packages are
not installed is skipped, not reported as a failure.
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent
SKIP = {"prep_data.py"}  # downloads data; not a test


def projects(names):
    if names:
        return [ROOT / n.rstrip("/") for n in names]
    return sorted(p for p in ROOT.iterdir() if p.is_dir() and p.name[:2].isdigit())


def run(path):
    result = subprocess.run(
        [sys.executable, "-m", "doctest", path.name],
        cwd=path.parent, capture_output=True, text=True,
    )
    if result.returncode == 0:
        return "ok", ""
    if "ModuleNotFoundError" in result.stderr:
        return "skip", result.stderr.strip().splitlines()[-1]
    return "FAIL", (result.stdout + result.stderr).strip()


def main():
    totals = {"ok": 0, "skip": 0, "FAIL": 0}
    for project in projects(sys.argv[1:]):
        print(project.name)
        for path in sorted(project.glob("*.py")):
            if path.name in SKIP:
                continue
            status, detail = run(path)
            totals[status] += 1
            print(f"  {status:4}  {path.name}" + (f"  ({detail})" if status == "skip" else ""))
            if status == "FAIL":
                print("\n".join("        " + line for line in detail.splitlines()[:20]))
    print(f"\n{totals['ok']} passed, {totals['FAIL']} failed, {totals['skip']} skipped")
    sys.exit(1 if totals["FAIL"] else 0)


if __name__ == "__main__":
    main()
