#!/usr/bin/env python3
"""Export one committed revision into a new directory outside the working tree."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tarfile


def export_baseline(repo, revision, destination):
    # A caller such as a Git hook may export paths to a different worktree and object store.
    config_sources = {"GIT_CONFIG_GLOBAL", "GIT_CONFIG_SYSTEM", "GIT_CONFIG_NOSYSTEM"}
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_") or k in config_sources}
    env.update(GIT_NO_LAZY_FETCH="1", GIT_ALLOW_PROTOCOL="")

    def git_value(*args):
        return subprocess.check_output(["git", "-C", repo, *args], env=env, text=True).rstrip("\n")

    root = Path(git_value("rev-parse", "--show-toplevel")).resolve()
    commit = git_value("rev-parse", "--verify", "--end-of-options", revision + "^{commit}")
    if destination.is_symlink():
        raise ValueError("Choose a new destination, not an existing symlink")
    destination = destination.resolve()
    if destination.is_relative_to(root):
        raise ValueError("Choose a fresh directory outside the source working tree")
    destination.mkdir(mode=0o700)
    try:
        command = ["git", "-C", root, "archive", "--format=tar", commit]
        with subprocess.Popen(command, env=env, stdout=subprocess.PIPE) as proc:
            with proc.stdout, tarfile.open(fileobj=proc.stdout, mode="r|") as archive:
                archive.extractall(destination, filter="data")
            if proc.wait():
                raise ValueError("Git did not finish exporting the selected revision")
    except BaseException:
        shutil.rmtree(destination)
        raise
    return commit


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    parser.add_argument("revision")
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    try:
        print(export_baseline(args.repo, args.revision, args.destination))
    except (OSError, ValueError, subprocess.CalledProcessError, tarfile.TarError) as error:
        parser.exit(1, f"{parser.prog}: {error}\n")
