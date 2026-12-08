"""Build the two source archives for the width-three paper from a tagged checkout."""
from hashlib import sha256
from pathlib import Path
import sys
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

PAPER = Path(__file__).resolve().parent
BASE = PAPER.parent
VERSION = "width-three-v1.0.0"


def archive(path, files):
    with ZipFile(path, "w") as z:
        for name, data in sorted(files.items()):
            info = ZipInfo(name)
            info.external_attr = (0o100755 if name.endswith(".sh") else 0o100644) << 16
            z.writestr(info, data, compress_type=ZIP_DEFLATED, compresslevel=6 if path.name == "source.zip" else 9)


def main(dest):
    dest.mkdir(exist_ok=True, parents=True)
    files = {name: (BASE / name).read_bytes() for name in (
        "verify/check.py", "verify/replay.py", "verify/adaptive_check.py",
        "verify/adaptive_replay.py", "verify/weights.json", "verify/adaptive_weights.json",
        "equality/check.py", "equality/weights.json", "related/gold/check.py",
        "related/gold/replay.py", "related/gold/census.py", "related/gold/fork_weights.json",
        "related/gold/gold_weights.json", "related/w10.py", "audit/coverage.py",
        "audit/linear.py", "audit/censuses.py", "audit/cutoff.py", "audit/events.cpp",
        "audit/results.txt", "reproduce-width-three.sh", "width-three-verified.txt",
    )}
    files["README.txt"] = (PAPER / "verification.txt").read_bytes()
    files["WIDTH-SHA256SUMS"] = "".join(
        f"{sha256(data).hexdigest()}  ./{name}\n" for name, data in sorted(files.items())
    ).encode()
    archive(dest / (VERSION + ".zip"), {f"{VERSION}/{k}": v for k, v in files.items()})
    archive(dest / "source.zip", {"balanced-comparisons/manuscript/main.tex": (PAPER / "main.tex").read_bytes()})


if __name__ == "__main__":
    main(Path(sys.argv[1]))
