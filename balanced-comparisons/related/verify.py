"""Run the additional exact checks, including two independent gold replays."""
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def run(path):
    print("Running", path, flush=True)
    script = HERE / path
    subprocess.run([sys.executable, "-I", "-S", "-B", str(script)],
                   cwd=script.parent, check=True)


if __name__ == "__main__":
    for path in ("w10.py", "check_degree.py", "../equality/check.py",
                 "gold/check.py", "gold/replay.py"):
        run(path)
    print("All additional exact checks passed.")
