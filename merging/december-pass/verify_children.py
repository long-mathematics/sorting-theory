"""Regenerate each possible first comparison and replay its child test."""

from concurrent.futures import ThreadPoolExecutor
from itertools import groupby
from pathlib import Path
import subprocess
import tempfile

here = Path(__file__).resolve().parent
certificate = (here / "children.txt").read_text()
records = [list(map(int, line.split())) for line in certificate.splitlines()]
with tempfile.TemporaryDirectory() as directory:
    temp = Path(directory)
    binary = temp / "children"
    subprocess.run(["c++", "-O3", "-std=c++17",
                    here / "children.cpp", "-o", binary], check=True)
    roots = subprocess.check_output([binary, "roots"], text=True)
    expected = [record[:4] for record in records]
    if [list(map(int, line.split())) for line in roots.splitlines()] != expected:
        raise RuntimeError("the generated candidate list differs from the certificate")
    # Each length has its own memo table. Sharing is unnecessary across lengths.
    def replay(group):
        queries = "".join(" ".join(map(str, record)) + "\n" for record in group)
        actual = subprocess.check_output([binary, "replay"], input=queries, text=True)
        if actual != queries:
            raise RuntimeError(f"child test differs at length {group[0][0]}")

    groups = [list(group) for _, group in groupby(records, key=lambda row: row[0])]
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(replay, groups))
print(f"Verified {len(records)} candidate roots and their child tests.")
