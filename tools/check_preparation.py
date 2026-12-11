"""3構成の全ファイル、固定課題、実行順、未実行テンプレートを検証する。"""
import argparse
import json
import subprocess
import tempfile
from pathlib import Path

from prepare_arms import ROOT, SKILL, digest, load_plugin, reduced
from prepare_plans import clean_source, load


def check(repo):
    full = load_plugin(repo)
    configurations = {}
    for arm in ("A", "D", "E"):
        base = ROOT / "arms" / arm
        manifest = load(ROOT / f"arms/{arm}.manifest.json")
        observed = {p.relative_to(base).as_posix(): p.read_bytes() for p in base.rglob("*") if p.is_file()}
        expected = full
        if arm == "A":
            expected = {".gitkeep": b""}
        if arm == "E":
            expected = {k: v for k, v in full.items() if reduced(k)}
            expected[SKILL + "SKILL.md"] = (ROOT / "tools/arm-e/SKILL.md").read_bytes()
        if observed != expected:
            raise ValueError(f"{arm}: file set or content differs from the fixed inputs")
        entries = [{"path": k, "sha256": digest(v)} for k, v in sorted(observed.items())]
        tree = digest("".join(f"{e['sha256']}  {e['path']}\n" for e in entries).encode())
        if entries != manifest["files"] or tree != manifest["tree_sha256"] or len(entries) != manifest["file_count"]:
            raise ValueError(f"{arm}: invalid manifest")
        configurations[arm] = {"files": len(entries), "sha256": tree}

    tool, cases = clean_source(repo)
    selection = load(ROOT / "settings/stage1-selection.json")
    pilot = set(selection["applicable"] + selection["non_applicable_or_unknown"])
    schedules = {}
    with tempfile.TemporaryDirectory() as temp:
        tmp = Path(temp)
        for settings in sorted((ROOT / "settings").glob("stage[12]-?-?.json")):
            name = settings.stem
            plan = load(ROOT / f"plans/{name}.json")
            replayed = json.loads(subprocess.check_output(["node", str(tool), "plan", str(cases), str(settings)]))
            if plan != replayed:
                raise ValueError(f"{name}: plan differs from upstream output")
            active = load(ROOT / f"plans/{name}.order.json")
            indices = [i for i, p in enumerate(plan["packets"]) if name.startswith("stage2") or p["case_id"] in pilot]
            if active != indices:
                raise ValueError(f"{name}: packet selection or order differs")
            template = tmp / "template.json"
            template.write_text(json.dumps(plan["results_template"]), encoding="utf8")
            report = json.loads(subprocess.check_output(["node", str(repo / "scripts/java-evidence-delta-audit.mjs"),
                                                         str(cases), str(settings), str(template), str(tmp)]))
            integrity = report["integrity"]
            if integrity["verified_observations"] != 0 or integrity["unrun_observations"] != len(plan["packets"]):
                raise ValueError(f"{name}: expected all observations unrun")
            schedules[name] = dict(active=len(active), **integrity)
    if set(schedules) != {f"stage{i}-{pair}" for i in (1, 2) for pair in ("A-E", "E-D")}:
        raise ValueError("expected four schedules")
    return dict(preparation="pass", configurations=configurations, schedules=schedules)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    print(json.dumps(check(parser.parse_args().source.resolve()), indent=2))
