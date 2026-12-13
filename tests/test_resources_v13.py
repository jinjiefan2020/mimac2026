from pathlib import Path
from importlib.resources import files
import json, subprocess, sys
from mimac2026.gym_api import FabEnv

ROOT = Path(__file__).resolve().parents[1]

def _invoke(*args):
    return subprocess.run([sys.executable, str(ROOT / "run_benchmark.py"), "--check-routes", *args],
                          capture_output=True, text=True)

def test_config_override(tmp_path):
    raw = json.loads(files("mimac2026").joinpath("data").joinpath("fab_config.json").read_bytes())
    raw["arrival_process"]["rate_lots_per_hour"] = 7.25
    custom = tmp_path / "custom.json"
    custom.write_text(json.dumps(raw))
    assert FabEnv(config_path=custom).config.arrival_rate_lots_h == 7.25
    assert FabEnv().config.arrival_rate_lots_h != 7.25

def test_routes_from_release_zip_or_vcs():
    if (ROOT / "data/routes.json").is_file():
        assert _invoke().stdout.strip() == "316 route steps validated"
    else:
        assert "Release ZIP" in _invoke().stderr

def test_missing_explicit_routes(tmp_path):
    result = _invoke("--routes", str(tmp_path / "not-a-file"))
    assert result.returncode == 2 and "Release ZIP" in result.stderr

def test_invalid_routes_rejected(tmp_path):
    bad = tmp_path / "routes.json"
    bad.write_text('{"products": {}}')
    result = _invoke("--routes", str(bad))
    assert result.returncode == 2 and "product IDs differ" in result.stderr
