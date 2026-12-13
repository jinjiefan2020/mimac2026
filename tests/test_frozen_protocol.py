"""Check the source and the generated package mirror against the formal T1 run."""
from importlib.resources import files
from pathlib import Path
import hashlib
import json
import subprocess
import sys

from mimac2026.gym_api import FabEnv
from mimac2026 import cli
from mimac2026 import FabConfig
from mimac2026.model import FabConfig as ModelConfig

ROOT = Path(__file__).resolve().parents[1]
FORMAL = ROOT / "results/formal-t1/validation.json"

def test_engine_and_config_hashes():
    protocol = json.loads(FORMAL.read_bytes())["protocol"]
    assert protocol == json.loads((ROOT / "replay-lock.json").read_bytes())["protocol"]
    engine = ROOT / "mimac2026/_engine"
    hashes = {p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in engine.glob("*.py")}
    assert len(hashes) == 7
    assert hashes == protocol["engine_sha256"]
    default = files("mimac2026").joinpath("data").joinpath("fab_config.json").read_bytes()
    assert list(ROOT.glob("data/fab_config.json")) == []
    assert [p.relative_to(ROOT).as_posix() for p in (ROOT/"mimac2026").rglob("fab_config.json")] == ["mimac2026/data/fab_config.json"]
    assert hashlib.sha256(default).hexdigest() == protocol["config_sha256"]
    assert ModelConfig is FabConfig
    assert isinstance(FabEnv().config, FabConfig)

def test_serial_execution_does_not_start_pool(monkeypatch):
    def forbidden(*args, **kwargs):
        raise AssertionError("The one-worker default must not start a worker subprocess.")
    monkeypatch.setattr(cli, "ProcessPoolExecutor", forbidden)
    monkeypatch.setattr(cli, "run_case", lambda job: job + 1)
    assert list(cli.execute_cases([(1,), (2,)], 1)) == [2, 3]

def test_missing_config_has_actionable_error(tmp_path):
    result = subprocess.run([sys.executable, str(ROOT / "run_benchmark.py"), "--config", "missing.json"],
                            capture_output=True, text=True, cwd=tmp_path)
    assert result.returncode == 2
    assert "data/fab_config.json" in result.stderr

def test_tampered_replication_protocol_rejected(tmp_path):
    raw = json.loads(FORMAL.read_bytes())
    raw["protocol"]["engine_sha256"]["sim.py"] = "0" * 64
    (tmp_path / "bad.json").write_text(json.dumps(raw))
    result = subprocess.run([sys.executable, str(ROOT / "run_benchmark.py"), "--replications","30",
                             "--warmup-days","60","--run-days","365","--replication-data","bad.json"],
                            capture_output=True, text=True, cwd=tmp_path)
    assert result.returncode == 2
    assert "does not match" in result.stderr
    assert not (tmp_path / "results").exists()
