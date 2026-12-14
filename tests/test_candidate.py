from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]

def test_only_formal_reference_files_ship():
    assert sorted(p.relative_to(ROOT / "results").as_posix() for p in (ROOT / "results").rglob("*") if p.is_file()) == [
        "formal-t1/metrics.csv", "formal-t1/validation.json"]

def test_guard_reference_archive(tmp_path):
    (tmp_path / "replay-lock.json").write_text("{}")
    ref = tmp_path / "results" / "formal-t1"
    ref.mkdir(parents=True)
    for dest in (ref, ref.parent):
        q = subprocess.run([sys.executable, str(ROOT / "run_benchmark.py"), "--output-dir", str(dest),
                            "--replication-data", str(tmp_path / "no-input.json")],
                           capture_output=True, text=True, cwd=tmp_path)
        assert q.returncode == 2 and "read-only" in q.stderr
        assert not list(ref.iterdir())

def test_citation_and_contribution_scope():
    citation = (ROOT / "CITATION.cff").read_text()
    assert 'name: "SemiconFab.org"' in citation
    from mimac2026 import __version__
    assert f'version: "{__version__}"' in citation
    assert f'version = "{__version__}"' in (ROOT / "pyproject.toml").read_text()
    assert "date-released:" in citation
    assert "Signed-off-by" in (ROOT / "CONTRIBUTING.md").read_text()
    assert all(key in citation for key in ("Apache-2.0", "CC-BY-4.0"))
    for f in ("README.md", "LICENSING.md", "pyproject.toml"):
        assert "Apache-2.0 AND CC-BY-4.0" in (ROOT / f).read_text()
    assert (ROOT/"LICENSES/CC-BY-4.0.txt").stat().st_size > 10000
