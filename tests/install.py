"""Test the actual Skills CLI in disposable project directories."""

import argparse
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
URL = "https://github.com/bobliu1023/blinkyops"
CLI = "skills@1.10.1"
SKILLS = ROOT / "skills"


def snapshot(path):
    return {p.relative_to(path): p.read_bytes() for p in path.rglob("*") if p.is_file()}


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def check(project, agent, directory, source, single=False):
    project.mkdir()
    home = project.parent / "home"
    home.mkdir(exist_ok=True)
    env = dict(os.environ, HOME=str(home), USERPROFILE=str(home),
               XDG_CONFIG_HOME=str(home / ".config"), DISABLE_TELEMETRY="1",
               CODEX_HOME=str(home / ".codex"), CLAUDE_CONFIG_DIR=str(home / ".claude"))

    def run(*args):
        command = [shutil.which("npx") or "npx", "--yes", CLI, *args]
        result = subprocess.run(command, cwd=project, env=env, capture_output=True,
                                text=True, encoding="utf-8", timeout=150)
        require(result.returncode == 0, result.stdout + result.stderr)
        return result.stdout

    selected = "blinkyops-plan" if single else "*"
    requested = {selected} if single else {p.name for p in SKILLS.iterdir() if p.is_dir()}
    installed = project / directory / "skills"
    sentinel = project / "AGENTS.md"
    sentinel.write_bytes(b"Existing instructions\n")
    add = ("add", source, "-a", agent, "--skill", selected, "-y")
    run(*add)

    def verify(expected):
        entries = json.loads(run("list", "-a", agent, "--json"))
        actual = {item["name"] for item in entries if item["scope"] == "project"}
        require(actual == expected, f"{agent} inventory differs: {actual ^ expected}")
        for name in expected:
            require(snapshot(installed / name) == snapshot(SKILLS / name),
                    f"{agent} installed different files for {name}")
        require(sentinel.read_bytes() == b"Existing instructions\n", "Changed AGENTS.md")

    verify(requested)
    print(f"{agent}: verified {len(requested)} skill(s) including templates and licenses", flush=True)
    if single:
        return

    # The source is a disposable copy. Simulate an upgrade without editing the checkout.
    if source != URL:
        relative = Path("blinkyops-plan/assets/change.md")
        asset = Path(source) / "skills" / relative
        asset.write_bytes(asset.read_bytes() + b"\nUpdated fixture\n")
        run(*add)
        require((installed / relative).read_bytes() == asset.read_bytes(), "Stale template")
        print("Reinstall refreshed the template", flush=True)
        asset.write_bytes((SKILLS / relative).read_bytes())
        run(*add)
        verify(requested)

    run("remove", "blinkyops-debug", "-a", agent, "-y")
    verify(requested - {"blinkyops-debug"})
    require(not (installed / "blinkyops-debug").exists(), "Skill remains after removal")
    print("Removed one skill and preserved the others", flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--github", action="store_true", help="Test the public repository URL")
    options = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="blinkyops-") as folder:
        base = Path(folder)
        if options.github:
            source = URL
        else:
            shutil.copytree(SKILLS, base / "source" / "skills")
            source = str(base / "source")
        check(base / "codex", "codex", ".agents", source)
        check(base / "claude", "claude-code", ".claude", source, single=True)
        check(base / "cursor", "cursor", ".agents", source, single=True)


if __name__ == "__main__":
    main()
