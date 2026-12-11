"""共通評価器の plan 出力を保存し、実行対象を元のパケット順で抽出する。"""
import argparse
import hashlib
import json
import subprocess
from pathlib import Path

from prepare_arms import ROOT, REVISION


def load(path):
    return json.loads(path.read_bytes())


def write(path, data):
    path.write_bytes((json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode())


def clean_source(repo):
    paths = ["scripts/java-evidence-delta-eval.mjs", "scripts/compare-skill-evals.mjs",
             "scripts/java-evidence-delta-audit.mjs", "plugins/java-implementation/evals/implementation-deltas/cases.json"]
    for name in paths:
        original = subprocess.check_output(["git", "-C", str(repo), "cat-file", "blob", f"{REVISION}:{name}"])
        if (repo / name).read_bytes() != original:
            raise ValueError(f"fixed source differs: {name}")
    return repo / paths[0], repo / paths[-1]


def generate(repo):
    tool, cases = clean_source(repo)
    selection = load(ROOT / "settings/stage1-selection.json")
    pilot = set(selection["applicable"] + selection["non_applicable_or_unknown"])
    definitions = {row["id"]: row for row in load(cases)["cases"]}
    if (len(pilot) != 12 or len(selection["applicable"]) != 8 or len(selection["non_applicable_or_unknown"]) != 4
            or any(not definitions[k]["expected"] for k in selection["applicable"])
            or any(definitions[k]["expected"] for k in selection["non_applicable_or_unknown"])):
        raise ValueError("invalid 8+4 pilot selection")
    hosts = load(ROOT / "settings/hosts.json")
    answer, grader = hosts["answer"], hosts["grader"]
    rubric_hash = hashlib.sha256((ROOT / "settings/grading.md").read_bytes()).hexdigest()
    conditions = {
        "model": answer["model"], "host": f"codex exec {answer['version']} / {hosts['platform']}",
        "evaluator": f"claude -p {grader['version']} / {grader['model']} / grading.md sha256:{rubric_hash}",
        "budget": f"answer effort={answer['effort']}, grader effort={grader['effort']}",
        "external_access": "model inference only; no external retrieval or user integrations",
        "prompt_template": "exact UTF-8 case prompt, no wrapper",
    }
    revisions = {}
    for arm in ("A", "D", "E"):
        tree = load(ROOT / f"arms/{arm}.manifest.json")["tree_sha256"]
        revisions[arm] = f"{arm}@{REVISION}:sha256:{tree}"
    for stage, trials in ((1, 1), (2, hosts["stage2_trials"])):
        for left, right in (("A", "E"), ("E", "D")):
            name = f"stage{stage}-{left}-{right}"
            settings = ROOT / f"settings/{name}.json"
            write(settings, dict(conditions=conditions, trials=trials, cost_unit=None,
                                 baseline_revision=revisions[left], candidate_revision=revisions[right]))
            plan = json.loads(subprocess.check_output(["node", str(tool), "plan", str(cases), str(settings)]))
            write(ROOT / f"plans/{name}.json", plan)
            active = [i for i, p in enumerate(plan["packets"]) if stage == 2 or p["case_id"] in pilot]
            if len(active) != (24 if stage == 1 else 96 * trials):
                raise ValueError(f"unexpected number of packets in {name}")
            write(ROOT / f"plans/{name}.order.json", active)
            print(f"{name}: {len(active)} active / {len(plan['packets'])} planned; all unrun")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    generate(parser.parse_args().source.resolve())
