# Contributing to MIMAC-2026

SemiconFab.org maintains this benchmark. These guidelines cover the simulator,
its synthetic data and its documentation, not the teaching website.

## Rights and sign-off

Check [the license map](LICENSING.md) before contributing. Only contribute
material you can provide under the applicable outbound terms. The applicable incoming license matches the target component. If terms are
unclear, stop and ask the maintainers before sharing a patch. Include source,
authorship, attribution and license evidence for third-party material. Do not
include confidential fab records, proprietary datasets, credentials or vendor files.

Read the [Developer Certificate of Origin 1.1](https://developercertificate.org/).
For each contribution you are entitled to sign, use `git commit -s` with your
own name and email. Review the resulting `Signed-off-by` line before submitting.
Do not sign for anyone else. Sign-off does not resolve the rights of earlier
contributors or authorize a license change.

## Run and verify

Use a clean Python environment (3.9 or newer) in the checkout:

    python -m pip install '.[test]' build
    python -m pytest -q
    python run_benchmark.py --check-routes
    python -m build

For installation checks, install each built distribution in a separate
fresh environment and run the quick example from the README outside the
checkout. Check the default configuration and a custom configuration.
For bitwise reproduction, use the interpreter and dependencies in
`replay-requirements.txt` and the formal replay command in README.md.

## Benchmark reports

Record the commit, SPEC version, seven engine hashes, configuration hash,
Python, NumPy and SimPy versions, dispatch policy, arrival rate, seed list,
replication count, warmup days, evaluation days, output units and any
deviations. Include raw replications and a reproducible command. Say
whether this was a fresh simulation or a replay. Report all gates,
including failures and pending reviews, not just successful checks.

Keep new runs outside the checked-in reference directory. Never change
the seven frozen files or the reference results in place. A changed engine
requires a new version, fresh results or an explicit old-hash label, and
a documented comparison. Include tests for the behavior you change.
