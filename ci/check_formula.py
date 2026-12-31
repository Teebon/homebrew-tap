"""Compare the Formula against a reviewed public release snapshot, without evaluating Ruby."""
import json
import re
from pathlib import Path

def check(ok, message):
    if not ok:
        raise SystemExit(message)

def unique(pairs):
    check(len(dict(pairs)) == len(pairs), "duplicate release field")
    return dict(pairs)

formula = Path("Formula/toukan.rb")
snapshot = Path("ci/release.json")
check(all(p.is_file() and not p.is_symlink() for p in (formula,snapshot)), "missing or linked input")
release = json.loads(snapshot.read_text(), object_pairs_hook=unique)
check(set(release) == {"version","asset","digest"}, "unexpected release fields")
version = release["version"]
check(re.fullmatch(r"\d+\.\d+\.\d+",version), "invalid version")
check(re.fullmatch("sha256:[a-f0-9]{64}",release["digest"]), "invalid digest")
asset = f"toukan-v{version}-darwin-arm64.tar.gz"
check(asset == release["asset"], "wrong release asset")
src = formula.read_text().splitlines()
check(src[0] == "class Toukan < Formula", "unexpected Formula")
for key, value in {
    "version": version, "sha256": release["digest"].split(":")[1],
    "url": f"https://github.com/Teebon/homebrew-tap/releases/download/cli-v{version}/{asset}",
    "depends_on arch:": ":arm64", "depends_on macos:": ":golden_gate",
}.items():
    expected = value if key.startswith("depends_on") else json.dumps(value)
    lines = [line.strip() for line in src if re.match(r"^\s*"+re.escape(key)+r"(?=\s|\()", line)]
    check(lines == [key + " " + expected], "missing, duplicate or inconsistent " + key)
print("Formula matches pinned release", version, asset)
