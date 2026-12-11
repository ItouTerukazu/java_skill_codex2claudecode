"""固定コミットの Git blob から、Git の改行設定に依存せず A/D/E を作る。"""
import argparse
import hashlib
import json
import os
import subprocess
from io import BytesIO
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REVISION = "64d09501f75d0cd734a6e63e6ea9089474416181"
PLUGIN = "java-implementation"
SKILL = f"{PLUGIN}/skills/{PLUGIN}/"
REDUCED_DOCS = {
    "architecture.md", "build-verification.md", "contracts.md", "java-jvm.md",
    "library-selection.md", "validation-contracts.md",
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def load_plugin(repo, executable_paths=None):
    git = ["git", "-C", str(repo)]
    prefix = f"plugins/{PLUGIN}/"
    listing = subprocess.check_output(git + ["ls-tree", "-rz", REVISION, prefix])
    entries = []
    for record in listing.split(b"\0"):
        if not record:
            continue
        metadata, path = record.decode().split("\t", 1)
        if path.startswith(prefix + "evals/"):
            continue
        mode, kind, oid = metadata.split()
        if kind != "blob" or mode not in {"100644", "100755"}:
            raise ValueError(f"unexpected Git entry: {path}")
        if mode == "100755" and executable_paths is not None:
            executable_paths.add(path.removeprefix("plugins/"))
        entries.append((path.removeprefix("plugins/"), oid))
    requests = "".join(oid + "\n" for _, oid in entries).encode()
    stream = BytesIO(subprocess.check_output(git + ["cat-file", "--batch"], input=requests))
    files = {}
    for path, oid in entries:
        actual, kind, length = stream.readline().decode().split()
        if actual != oid or kind != "blob":
            raise ValueError(f"unexpected blob: {path}")
        files[path] = stream.read(int(length))
        if stream.read(1) != b"\n":
            raise ValueError(f"unexpected blob length: {path}")
    return files


def reduced(path):
    if not path.startswith(SKILL):
        return True
    name = path.removeprefix(SKILL)
    if name.startswith(("agents/", "references/implementation-deltas/")):
        return True
    if name.startswith("references/"):
        ref = name.removeprefix("references/")
        return ref in REDUCED_DOCS or ref.startswith("domain-")
    return name in {"SKILL.md", "assets/library-assessment.example.json",
                    "assets/library-assessment.schema.json"}


def materialize(output, arm, files, original, executable_paths):
    directory = output / arm
    existing = {p.relative_to(directory).as_posix() for p in directory.rglob("*") if p.is_file()}
    if extra := existing - files.keys():
        raise ValueError(f"{directory} contains unexpected files: {sorted(extra)}")
    manifest = []
    for path, data in sorted(files.items()):
        target = directory / path
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists() and target.read_bytes() != data:
            raise ValueError(f"local content differs: {target}")
        if not target.exists():
            target.write_bytes(data)
        if os.name == "posix" and path in executable_paths:
            target.chmod(target.stat().st_mode | 0o111)
        manifest.append({"path": path, "sha256": digest(data)})
    removed = [{"path": path, "sha256": digest(data)} for path, data in sorted(original.items())
               if files.get(path) != data]
    tree = digest("".join(f"{e['sha256']}  {e['path']}\n" for e in manifest).encode())
    record = dict(arm=arm, source_revision=REVISION, tree_sha256=tree, file_count=len(files),
                  removed_or_replaced_from_D=removed, files=manifest)
    (output / f"{arm}.manifest.json").write_bytes((json.dumps(record, indent=2) + "\n").encode())
    print(f"{arm}: {len(files)} files, sha256 {tree}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    args = parser.parse_args()
    executable_paths = set()
    full = load_plugin(args.source, executable_paths)
    small = {p: b for p, b in full.items() if reduced(p)}
    small[SKILL + "SKILL.md"] = (ROOT / "tools/arm-e/SKILL.md").read_bytes()
    for arm, files in (("A", {".gitkeep": b""}), ("D", full), ("E", small)):
        materialize(ROOT / "arms", arm, files, full if arm == "E" else {}, executable_paths)
