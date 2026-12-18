#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Release a new version of Zusam. dev/release-checklist.md gives the steps.

    dev/release.py prepare [VERSION]  make the release commit on next
    dev/release.py pr                 push next and open the release pull request
    dev/release.py finish             tag master, publish the release, push the image
    dev/release.py image VERSION      build the image of an existing tag and push it

If podman is installed and you want docker, set CONTAINER_PGRM=docker.
"""

import argparse
import datetime
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import NoReturn

ROOT = Path(__file__).resolve().parent.parent
REPO = "zusam/zusam"
REMOTE = "origin"
DEV = "next"
MAIN = "master"
IMAGE = "docker.io/zusam/zusam"
CHANGELOG = "CHANGELOG.md"
VERSION_FILES = ["api/.env", "app/package.json", "app/package-lock.json"]
UPGRADE_NOTE = (
    "To upgrade, follow the [upgrade guide]"
    "(https://github.com/zusam/zusam/blob/master/documentation/update.md)."
)


def fail(message: str) -> NoReturn:
    sys.exit(f"error: {message}")


def run(*cmd: str | Path, cwd: Path = ROOT, stdin: str | None = None) -> None:
    """Run a command that the user sees."""
    args = [str(arg) for arg in cmd]
    print("+", shlex.join(args), flush=True)
    subprocess.run(args, cwd=cwd, input=stdin, text=True, check=True)


def output(*cmd: str) -> str:
    """Run a command and return its standard output."""
    result = subprocess.run(cmd, cwd=ROOT, text=True, check=True, stdout=subprocess.PIPE)
    return result.stdout.strip()


def succeeds(*cmd: str) -> bool:
    return subprocess.run(cmd, cwd=ROOT, capture_output=True).returncode == 0


def confirm(question: str) -> bool:
    return input(f"{question} [y/N] ").strip().lower() in ("y", "yes")


def env_version(text: str) -> str:
    match = re.search(r'^VERSION="([^"]*)"$', text, re.MULTILINE)
    if not match:
        fail("api/.env has no VERSION line.")
    return match.group(1)


def section(text: str, heading: str) -> str:
    """Return the text under heading, up to the next heading of the same level."""
    level = heading.split(" ")[0]
    pattern = rf"^{re.escape(heading)}[^\n]*\n(.*?)(?=^{level} |\Z)"
    match = re.search(pattern, text, re.MULTILINE | re.DOTALL)
    if not match:
        fail(f"{CHANGELOG} has no {heading} section.")
    return match.group(1).strip()


def set_version(version: str) -> None:
    path = ROOT / "api/.env"
    text = path.read_text(encoding="utf-8")
    text = re.sub(r'^VERSION=".*"$', f'VERSION="{version}"', text, flags=re.MULTILINE)
    path.write_text(text, encoding="utf-8")
    for name in ("app/package.json", "app/package-lock.json"):
        path = ROOT / name
        data = json.loads(path.read_text(encoding="utf-8"))
        data["version"] = version
        if "packages" in data:
            data["packages"][""]["version"] = version
        # npm writes its JSON files with an indent of two spaces and a final newline.
        path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def build_and_push_image(version: str) -> None:
    program = os.environ.get("CONTAINER_PGRM") or shutil.which("podman") or "docker"
    names = [f"{IMAGE}:{version}"]
    if version == output("git", "tag", "--list", "--sort=-version:refname").split()[0]:
        names.append(f"{IMAGE}:latest")
    with tempfile.TemporaryDirectory(prefix="zusam-release-") as tmp:
        source = Path(tmp) / "zusam"
        run("git", "worktree", "add", "--detach", source, version)
        try:
            # This is the build of "make prod", from a clean checkout of the tag.
            # --pull and --no-cache give the image the newest Alpine packages.
            run("cpp", "-o", "Dockerfile", "container/dockerfile/prod.docker", cwd=source)
            tags = [f"--tag={name}" for name in names]
            run(program, "build", "--pull", "--no-cache", *tags, "--file=Dockerfile", ".",
                cwd=source)  # fmt: skip
        finally:
            run("git", "worktree", "remove", "--force", source)
    for name in names:
        run(program, "push", name)


def prepare(version: str) -> None:
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        fail(f"{version} is not a version of the form X.Y.Z.")
    if output("git", "branch", "--show-current") != DEV:
        fail(f"Switch to {DEV} first.")
    if output("git", "status", "--porcelain", "--untracked-files=no"):
        fail("Commit or stash the changes to the tracked files first.")
    changelog = (ROOT / CHANGELOG).read_text(encoding="utf-8")
    if "\n## [Unreleased]" not in changelog:
        fail(f"{CHANGELOG} has no [Unreleased] section.")

    set_version(version)
    today = datetime.date.today().isoformat()
    changelog = changelog.replace("\n## [Unreleased]", f"\n## [{version}] - {today}", 1)
    (ROOT / CHANGELOG).write_text(changelog, encoding="utf-8")
    # The build writes the version of app/package.json into dist/index.html.
    try:
        run("make", "compile-webapp")
    except subprocess.CalledProcessError:
        print("The build failed. The release files go back to their last commit.")
        run("git", "checkout", "--", CHANGELOG, *VERSION_FILES, "app/dist")
        raise
    run("git", "add", CHANGELOG, *VERSION_FILES)
    # app/.gitignore ignores dist/, so that the other commits do not change it.
    run("git", "add", "--all", "--force", "app/dist")
    run("git", "commit", "--message", f"Release {version}")
    run("git", "--no-pager", "show", "--stat", "--format=%h %s", "HEAD")
    print("\nRead the commit. Then run: make release-pr")


def open_pr() -> None:
    version = env_version(output("git", "show", f"{DEV}:api/.env"))
    changes = section(output("git", "show", f"{DEV}:{CHANGELOG}"), f"## [{version}]")
    log = section(changes, "### Log") + "\n"
    print(f"Title: {version}\n\n{log}")
    if not confirm(f"Push {DEV} to {REMOTE} and open this pull request against {MAIN}?"):
        return
    run("git", "push", REMOTE, f"{DEV}:{DEV}")
    run("gh", "pr", "create", f"--repo={REPO}", f"--base={MAIN}", f"--head={DEV}",
        f"--title={version}", "--body-file=-", stdin=log)  # fmt: skip
    print("\nWhen the CI passes, squash-merge the pull request. Then run: make release-finish")


def reset_dev_branch() -> None:
    """Point next at master, because the squash merge gives master a commit that next lacks."""
    master, dev = f"{REMOTE}/{MAIN}", f"{REMOTE}/{DEV}"
    run("git", "fetch", REMOTE)
    if not succeeds("git", "diff", "--quiet", master, dev):
        print(f"{dev} has changes that {master} does not have. {DEV} stays as it is.")
        return
    if confirm(f"Reset {DEV} to {MAIN} and force-push it to {REMOTE}?"):
        run("git", "push", f"--force-with-lease={DEV}:{dev}", REMOTE, f"{master}:refs/heads/{DEV}")
        run("git", "switch", DEV)
        run("git", "reset", "--keep", master)


def finish() -> None:
    run("git", "fetch", "--tags", REMOTE)
    commit = output("git", "rev-parse", f"{REMOTE}/{MAIN}")
    version = env_version(output("git", "show", f"{commit}:api/.env"))
    changes = section(output("git", "show", f"{commit}:{CHANGELOG}"), f"## [{version}]")
    notes = f"{UPGRADE_NOTE}\n\n{changes}\n"
    subject = output("git", "log", "-1", "--format=%h %s", commit)
    print(f"Release {version} from {subject}, with these notes:\n\n{notes}")
    if not confirm("Tag it, create the GitHub release, and build and push the image?"):
        return

    if not succeeds("git", "rev-parse", "--verify", "--quiet", f"refs/tags/{version}"):
        run("git", "tag", "--annotate", "--message", version, version, commit)
    run("git", "push", REMOTE, f"refs/tags/{version}")
    if not succeeds("gh", "release", "view", version, "--repo", REPO):
        run("gh", "release", "create", version, f"--repo={REPO}", "--verify-tag",
            f"--title={version}", "--notes-file=-", stdin=notes)  # fmt: skip
    reset_dev_branch()
    build_and_push_image(version)


def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("prepare").add_argument("version", nargs="?")
    commands.add_parser("pr")
    commands.add_parser("finish")
    commands.add_parser("image").add_argument("version")
    args = parser.parse_args()
    try:
        if args.command == "prepare":
            prepare(args.version or input("New version: ").strip())
        elif args.command == "pr":
            open_pr()
        elif args.command == "finish":
            finish()
        elif args.command == "image":
            run("git", "fetch", "--tags", REMOTE)
            build_and_push_image(args.version)
    except subprocess.CalledProcessError as error:
        fail(f"{shlex.join(map(str, error.cmd))} failed with exit code {error.returncode}.")
    except (KeyboardInterrupt, EOFError):
        sys.exit(130)


if __name__ == "__main__":
    main()
