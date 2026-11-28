# Architecture maintenance progress

Branch `arch/normalize-20261127` started from `1100a254c777c106071dd974e40a88c3fd10fbfe`. The linked worktree and common directory resolve to the assigned checkout and its project repository. Both assigned and canonical checkouts were clean at entry. Main points to the selected base. The unpublished delivery workbench at `91fb42ded8535e3bd80fb6e33af736fa0d64a353` is a separate branch with overlapping issue-controller files and an additional workflow, so its state is outside this source snapshot.

See the [system map](SYSTEM-MAP.md), [architecture decisions](DECISIONS.md) and [optimization pool](OPTIMIZATION-POOL.md).

## Coverage

| Base paths | Scope and inspection |
| --- | --- |
| 13 `.agent/` | Index, roles and repository-maintenance guidance. Workflow skills are categorized by the index and map to package contracts. |
| 3 `.github/` | Read all workflow definitions and trace their normal Python entrypoints, platform matrix and permissions. |
| 7 root files | README and provider instructions, boundary, Git attributes and ignores, and license. |
| 214 `distribution/` | Enumerate all versioned trees and hash files. Read the current package runtime and manifests at module boundaries. Read historical lineages and source pointers as inputs to their builders. No exhaustive per-file historical drift audit. |
| 20 `docs/` | Map architecture, runner, knowledge, protocol, how-to, research, diagrams and historical evidence by role. Deep read the architecture, package-candidate, current verification and documentation workflow relevant to caller contracts. |
| 7 `prototypes/` | Two controllers, shared worker contract, fixture and packet, readme and local receipt. Review coded behavior, downstream frozen dependencies and the separate workbench branch's changed-path list. |
| 5 `scripts/` and 5 `tests/` | Map the builder, validator and scanner commands, repository regressions and package-version contracts. |
| 16 `site/` | Map each entry page, first-party stylesheet and script, standalone and generated diagrams, versioned receipts and download boundary. Browser interaction was inspected statically. |
| 9 `templates/` | Inventory neutral human and agent templates by purpose. They have no application entrypoint. |
| **299 total** | Current tracked base. Upstream research and Floorplan internals, frozen historical source comparisons, hosted services and unpublished implementation are outside deep inspection. |

## Archive tooling

Code commit `859ec2e5f2bcb77ad5f5b4008c73bdf54218dc25`. Moved the existing archive reader and extractor without changing their rules. Both builders now use one deterministic ZIP writer and hash function. The candidate validator and distribution tests use the shared operations. Builder commands, flags, rendered file sets, version identities, receipts and no-overwrite checks keep their existing contracts.

| Windows CPython 3.14.5 check | Before | After |
| --- | --- | --- |
| `python -B scripts/build_candidate.py --check` | Exit 0, 41 payload files, archive SHA-256 `ac884a1173a75e36e5f419abf6c788c502d86048223a8a4127b3faf5c75b6c56` | Exit 0, identical output set |
| `python -B scripts/build_public4.py --check` | Exit 0, 42 payload files, archive SHA-256 `00567ec22a85971f588d6837f9acffd3b875af53b15dff0328e102c827e9ed14` | Exit 0, identical output set including the site download |
| `python -B -m unittest discover -s tests -p test_distribution.py` | Exit 1 after adding the regression. Importing `build_public4` loaded `validate_candidate`. | Exit 0, 8 tests. The new fixture imports in a fresh subprocess. |
| `python -B -m unittest discover -s tests -p "test_*.py"` | Exit 0, 63 tests, 313 seconds | Exit 0, 64 tests, 263 seconds. Overlapping runs make timings unsuitable for performance claims. |
| `python -B scripts/validate_candidate.py` with Git discovery stopped at the checkout | Exit 1. A run started on the base reached the repository regressions, hit their 300-second timeout and then hit a Windows access error cleaning up the temporary interpreter. The run crossed the source edit and is not an exact-base integrated result. | Exit 1 at the archive-tooling revision, with the same timeout and cleanup sequence. See [validator environment isolation](#validator-environment-isolation) for the separate follow-up. |
| `python -B -m unittest discover -s scripts -p test_check_public_boundary.py`, `python -B scripts/check_public_boundary.py`, and `--history` | Exit 0, 20 tests, 299 files and 236 reachable blobs with zero findings | Staged source and records scan exit 0, 304 files and zero findings |
| Documentation packet `lint` and current public.4 `check_package.py` | — | Exit 0, `selection_valid` and `package_bytes_match` with 42 files |
| Current public.4 `scripts/demo.py --output <fresh scratch path>`, followed by `handoff.py review` in a fresh process | — | Exit 0 for both with existing dependencies. `DEMO_LOCAL_PASSED`, `continuation_read`, five current sources, candidate result and pending Silver. The five first-run path and continuation unit tests also passed. |

The unattended loop recorded the failing assertion and one successful implementation attempt, then froze the five code/test paths. One earlier loop invocation was rejected by Windows command-line quoting before the check ran. The run record uses local scratch and is excluded from distribution.

An independent Claude Opus 5.5 reviewer issued **VERIFIED for the bounded local code batch**. The reviewer checked the five-file SHA-256 set, compared the moved reader/extractor to base, traced the retained compatibility imports, reproduced both byte checks and all eight distribution tests, and ran the four inline image tests and current boundary scan. Both objections were optional. Keeping the historical error text preserves the refusal contract. The test covers the observed validator dependency. A broader cross-lineage import policy is in the optimization pool. The review does not cover this mapping batch or qualify any release.

## Validator environment isolation

The repeated failure had the same boundary. Deterministic rebuilding, historical failure reproduction, extracted first run and continuation, four frozen suites and final package integrity had already returned successfully before each integrated run timed out on the repository suite. The timeout prevented an integrated success receipt. The temporary interpreter cleanup error followed the timeout. This failure path was present before archive modularization.

**Rejected budget-only attempt.** The first focused check went from exit 1 to exit 0 by checking command, working directory, receipt collection and 600-second budgets. The second independent review verified that code and instrumented both calls. Actual integrated validation still timed out at 600 seconds and then hit the same cleanup error. That intermediate attempt has no commit or integrated pass.

**Revised environment boundary.** The repository suite and its relevant helper subprocesses use the standard library. Package validation keeps the candidate virtual environment until its four suites and package checker have finished. The validator exits that temporary directory before running the same source suite on the invoking interpreter. The focused test instruments the normal `validate()` path and checks both executable choices, live versus cleaned-up directories, ordering, budgets and receipt output. It failed before the change and passed after.

An independent Claude Opus 5.5 reviewer issued **VERIFIED for the revised code** at validator SHA-256 `dfabd3a592591b96347c483f8957e4404503c0daa1aaa3d142f4f1b23ab1a107`. Both focused checks passed independently. The reviewer traced the source suite and its helper subprocesses, verified the package and cleanup order, and confirmed the existing flags, counts, skips, receipt and CI constraints. The dependency check was source inspection. The reviewer did not run the integrated validator or exercise timeout recovery.

**Integrated pass.** Code commit `a3cc7615b92bcdd6c5db4d87ff3b36c4b8db895d`. Running `python -B scripts/validate_candidate.py --receipt <local scratch receipt>` with Windows CPython 3.14.5 and `GIT_CEILING_DIRECTORIES` set to the checkout exited 0 and reported `LOCAL_VERIFIED`. The 86 packaged tests passed without skips. The temporary environment cleaned up and the 64 checkout tests passed in 386.603 seconds under the invoking interpreter. The synthetic demo preserved pending Silver, no Gold application, and stale/missing-source refusal. The validator checked 223 local links. The receipt and both focused check scripts remain in ignored local scratch because the receipt includes machine paths.

## Limits and holds

- `distribution/` and `site/downloads/` have zero changes relative to the base. This round exercised the synthetic public.4 demo and continuation with existing dependencies. A fresh environment for the current release, Linux, and compression on other interpreters were not rerun.
- The maintained scope is local. Browser, hosted CI, provider handoff, production readiness, installation acceptance and owner sign-off were not exercised.
- The final-run cleanup succeeded. Recovery from a genuine timeout inside the packaged stage and its failure receipt remain unverified.
- Frozen archive lineage and private operating state stay outside the code batch. See the [decision record](DECISIONS.md#decisions-held-for-separate-authorization) for the choices that would change that scope.
