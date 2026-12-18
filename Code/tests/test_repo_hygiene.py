import shutil
import subprocess

import pytest


def _tracked():
    if shutil.which("git") is None or subprocess.run(["git", "rev-parse"], capture_output=True).returncode != 0:
        pytest.skip("not a git checkout (e.g. the Docker image or an unpacked archive)")
    out = subprocess.run(["git", "ls-files"], capture_output=True, text=True, check=True).stdout
    return out.split()


def test_no_secrets_tracked():
    files = _tracked()
    assert ".env" not in files
    assert not any(f.startswith(("infra/", "Code/infra/")) for f in files)  # local endpoint settings hold API keys
    assert not any(f.startswith("runs/") for f in files)
