import subprocess
from pathlib import Path

import pytest
import yaml


ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.skipif(not (ROOT / ".git").exists(), reason="No Git index in source archive")
def test_no_ignored_files_in_git_index():
    # Catch files added with git add -f or tracked before .gitignore changed.
    tracked = subprocess.check_output(
        ["git", "ls-files", "--cached", "--ignored", "--exclude-from=.gitignore"],
        cwd=ROOT,
        text=True,
    )
    assert not tracked, f"Remove ignored files from the Git index:\n{tracked}"


def test_example_contains_no_private_values():
    config = yaml.safe_load((ROOT / "config.yaml.example").read_text(encoding="utf-8"))
    # Report field names only, never the values.
    populated = [
        f"{section}.{key}"
        for section, fields in config.items()
        for key, value in fields.items()
        if (key in {"phone", "viewer_name"} or key.endswith(("_id", "_key", "_token")))
        and value not in ("", None)
    ]
    assert not populated, f"Clear private fields in config.yaml.example: {populated}"
