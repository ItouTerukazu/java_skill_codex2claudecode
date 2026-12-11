"""Linux でのオフライン検査。モデル認証・推論は使用しない。"""
import json
import shutil
import signal
import subprocess
from pathlib import Path

from prepare_arms import ROOT


def runtime(command):
    executable = shutil.which(command)
    if not executable:
        raise RuntimeError(f"{command} is missing from PATH")
    return Path(executable).resolve()


def isolated(skill=None, plugin=None):
    node = runtime("node")
    codex_package = runtime("codex").parents[1]
    claude = runtime("claude")
    args = ["bwrap", "--unshare-all", "--die-with-parent", "--new-session", "--clearenv",
            "--ro-bind", "/usr", "/usr", "--ro-bind", "/etc", "/etc",
            "--symlink", "usr/bin", "/bin", "--symlink", "usr/lib", "/lib",
            "--symlink", "usr/lib64", "/lib64", "--proc", "/proc", "--dev", "/dev",
            "--tmpfs", "/tmp", "--dir", "/work", "--dir", "/home/eval/.codex",
            "--setenv", "HOME", "/home/eval", "--setenv", "CODEX_HOME", "/home/eval/.codex",
            "--setenv", "PATH", "/opt/bin:/usr/bin:/bin", "--setenv", "LANG", "C.UTF-8",
            "--ro-bind", str(node), "/opt/bin/node",
            "--ro-bind", str(codex_package), "/opt/codex",
            "--ro-bind", str(claude), "/opt/bin/claude",
            "--chdir", "/work"]
    if skill:
        args.extend(["--ro-bind", str(skill), "/home/eval/.agents/skills/java-implementation"])
    if plugin:
        args.extend(["--ro-bind", str(plugin), "/plugin"])
    return args


def codex_skills(base):
    args = base + ["node", "/opt/codex/bin/codex.js", "app-server"]
    with subprocess.Popen(args, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True) as server:
        def send(message):
            server.stdin.write(json.dumps(message) + "\n")
            server.stdin.flush()

        def receive(request_id):
            for line in server.stdout:
                event = json.loads(line)
                if event.get("id") == request_id:
                    if "error" in event:
                        raise RuntimeError(event["error"])
                    return event["result"]
            raise RuntimeError(f"Codex closed before response {request_id}")

        try:
            send({"id": 1, "method": "initialize", "params": {
                "clientInfo": {"name": "stage0", "version": "1"}, "capabilities": {"experimentalApi": True}}})
            receive(1)
            send({"method": "initialized"})
            send({"id": 2, "method": "skills/list", "params": {"cwds": ["/work"], "forceReload": True}})
            data = receive(2)["data"][0]
            if data.get("errors"):
                raise RuntimeError(data["errors"])
            return [s["name"] for s in data["skills"] if s.get("enabled", True)]
        finally:
            server.terminate()


def deadline(signum, frame):
    raise TimeoutError("host discovery timed out")


if __name__ == "__main__":
    signal.signal(signal.SIGALRM, deadline)
    for arm in ("A", "D", "E"):
        signal.alarm(50)
        plugin = ROOT / "arms" / arm / "java-implementation"
        skill = plugin / "skills/java-implementation" if arm != "A" else None
        base = isolated(skill=skill)
        subprocess.run(base + ["sh", "-ec", 'test -z "$(ls -A /work)"; test ! -e /mnt/g; '
                        'test ! -e /home/eval/.codex/auth.json; test ! -e /home/eval/.claude; '
                        'test -z "$(ls -A /home/eval/.codex)"; '
                        'test "$(grep : /proc/net/dev | cut -d: -f1 | xargs)" = "lo"'], check=True)
        names = sorted(codex_skills(base))
        if ("java-implementation" in names) != (arm != "A"):
            raise RuntimeError(f"{arm}: unexpected skill inventory {names}")
        print(json.dumps({"arm": arm, "codex_skills": names}, ensure_ascii=False), flush=True)
        if arm != "A":
            subprocess.run(isolated(plugin=plugin) + ["claude", "plugin", "validate", "/plugin"], check=True, timeout=30)
        signal.alarm(0)
