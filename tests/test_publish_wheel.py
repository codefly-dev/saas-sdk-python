import subprocess
import zipfile
from pathlib import Path

import pytest


@pytest.mark.parametrize(
    ("namespace", "tag", "error"),
    [
        ("packages.example/team", "v0.3.0", "SDK tag must match"),
        ("packages.example/team:other", "v0.2.0", "invalid OCI namespace"),
        ("https://packages.example/team", "v0.2.0", "invalid OCI registry hostname"),
    ],
)
def test_invalid_release_inputs_fail_before_registry_access(tmp_path, namespace, tag, error):
    with zipfile.ZipFile(tmp_path / "fixture.whl", "w") as archive:
        archive.writestr("fixture.dist-info/METADATA", "Name: example-sdk\nVersion: 0.2.0\n")
    publisher = Path(__file__).resolve().parents[1] / "scripts/publish-wheel.sh"
    result = subprocess.run([str(publisher), namespace, tag, str(tmp_path), "https://source.example/org/sdk", "a" * 40], capture_output=True, text=True)
    assert result.returncode != 0
    assert error in result.stderr
