# MIMAC-2026 · SemiconFab.org

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25171171.svg)](https://doi.org/10.5281/zenodo.25171171)

Synthetic 300 mm wafer-fab dispatching benchmark and Gymnasium-compatible
Python API. The [SemiconFab.org teaching site](https://semiconfab.org/benchmark)
is the visualization front end. Read [licensing notes](LICENSING.md).

Version 1.0.1 implements T1 dispatching for [SPEC v1.0](docs/SPEC-v1.0.md);
T2 and T3 are not implemented. No Gymnasium dependency is needed.

## Installation and first run

Python 3.9 or later. Install with _pip install ._ from this folder, or
install the built wheel using _pip install /path/to/mimac2026-1.0.1-py3-none-any.whl_.
Run from a fresh writable working directory (outside this checkout):

    mimac-benchmark --replications 1 --warmup-days 1 --run-days 7 --output-dir quick

The quick run includes FIFO, EDD, CR and a FIFO stress case; SPT shares
FIFO's values under the model's tie rule. These quick-run gates are preliminary.
Omit _--config_ for the packaged default, or use _--config /path/to/fab_config.json_.
The source-tree wrapper _python run_benchmark.py_ accepts the same flags.
By default, the CLI writes to results/ below the current working directory.
When run from this source tree's root it uses run-results/ instead, preserving the reference archive.
Keep experimental outputs separate from the checked-in formal results. With
_--jobs 1_ the CLI runs in-process; higher counts use a process pool.

    from mimac2026.gym_api import FabEnv
    env = FabEnv()
    observation, info = env.reset(seed=42)
    observation, reward, terminated, truncated, info = env.step(0)

## Formal T1 replication archive

The [formal result](results/formal-t1/validation.json) uses 30 seeds (100–129),
60 days of warmup, 365 days of evaluation. Its decisions are **Gate 1 PASS;
Gate 2 FAIL; Gate 3 FAIL; Gate 4 REVIEW REQUIRED**. This is not a claim that
all behavioral checks passed. See the [metrics](results/formal-t1/metrics.csv).
The two files in results/formal-t1/ are the only reference results.

To recompute the summary from the 120 saved records, not rerun the simulations,
use CPython 3.14.6 and install dependencies from replay-requirements.txt:

    mimac-benchmark --replications 30 --warmup-days 60 --run-days 365 --replication-data /path/to/results/formal-t1/validation.json --output-dir replay

The 7 original modules live byte-for-byte under mimac2026/_engine/. Only these
files are hashed as the original engine. The CLI and public import facades live
one level higher. The only default is mimac2026/data/fab_config.json, read via
importlib.resources by the CLI and the public Gym adapter. It includes complete
tool-group routes, so installed packages run offline. The supplemental annotated
table data/routes.json is source/ZIP-only, not included in the wheel or sdist.
Run _mimac-benchmark --check-routes --routes /path/to/routes.json_ to verify
the table against the selected configuration (tool groups, step indices,
required batch recipes). The table does not override the engine's routing; use
_--config_ for that. Without --routes, --check-routes looks only in the source tree.
See replay-lock.json, [deviations](docs/DEVIATIONS.md), [route appendix](docs/ROUTES-APPENDIX.md)
and the synthetic route supplement `data/routes.json` in the source ZIP. Run _python -m pytest_ from the checkout.

## Citation, licensing and contributions

Cite **SemiconFab.org, MIMAC-2026 Benchmark Testbed, version 1.0.1**.
See [CITATION.cff](CITATION.cff) and cite the actual commit used, SPEC,
engine hashes, seeds, warmup and evaluation length.

The distribution license expression is **Apache-2.0 AND CC-BY-4.0**: Apache-2.0
for the software; CC BY 4.0 for project-owned benchmark text, synthetic
configuration and routes, and the two formal T1 result files. Each component
has its own terms. No third-party sources or trademarks are relicensed.
See [scope and attribution](LICENSING.md) and [contributor guidance](CONTRIBUTING.md).
