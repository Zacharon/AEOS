# Architecture decisions

Current scope is the public source checkout. See the [system map](SYSTEM-MAP.md), [progress](PROGRESS.md) and [optimization pool](OPTIMIZATION-POOL.md).

## Shared archive operations

**Accepted for local implementation, 2026-11-28.** Applies to source-checkout builders and validators from commit `859ec2e5f2bcb77ad5f5b4008c73bdf54218dc25`.

At the base revision, the public.4 builder imported the historical validation journey for its ZIP reader, which also brought in the historical builder. Both builders independently implemented the same ZIP metadata, sort order, compression and SHA-256. Three callers needed byte-level operations. Only the validator needed the Windows journey.

| Option | Consequence |
| --- | --- |
| Leave the tools as written | Keeps tested behavior, with independent ZIP encoders and a public.4 builder coupled to the older journey. |
| Delete the historical builder or discard shared archive validation | Breaks the historical determinism check or drops validation of public.3 source and public.4 output. The candidate validator and public.4 builder are live callers. |
| Use a single parameterized release builder | Would mix lineage, patching, validation and output policies. There are two distinct recipes and no version migration requirement. |
| Put archive operations in a small module | Both versions keep their policy, timestamps, labels, outputs, no-overwrite behavior and CLI. Archive reading and extraction retain their existing refusal and manifest rules. |

Selected the shared module. Both builders call its serializer and digest. Public.4 calls its reader. The candidate validator calls its extractor and digest. Distribution tests use it directly. The existing import names in the validator and builders remain available. The source checkout has one implementation of these ZIP operations.

The red/green check reproduces the public.4 dependency on the historical journey in a fresh Python process. Existing reader, extraction and no-overwrite tests exercise their contracts. Both normal builder commands compare every rendered output to what Git tracks, including the site download. The [progress record](PROGRESS.md#archive-tooling) captures before/after evidence and independent review.

## Separate package and checkout validation

**Accepted for local implementation, 2026-11-28.** Implemented in `a3cc7615b92bcdd6c5db4d87ff3b36c4b8db895d`. The historical validator used its temporary package interpreter for the repository suite. Integrated runs stopped on that suite at 300 seconds twice, and again at 600 seconds after sharing the packaged timeout. The repository suite passed directly with the invoking Windows CPython 3.14.5 interpreter. The repository tests, prototypes and directly called public.4 helpers use the standard library. The candidate package's fresh dependency install is needed for the package journey and frozen Librarian tests.

| Option | Consequence |
| --- | --- |
| Keep the repository suite in the temporary interpreter and extend its timeout | Tried the 600-second budget already used for packaged tests. The repository suite still timed out. Another increase would defer failure and leave the same resource-lifetime issue. |
| Remove the duplicate repository test run from the validator | The Windows workflow calls the validator as its entrypoint. Removing the suite would reduce that workflow's coverage unless it gained a separate, equivalent step. |
| Split the two suites into separate CI steps | Could improve progress reporting, but would change the validator's local entrypoint and receipt contract or repeat CI configuration. |
| End the temporary package stage before the repository stage | Keep packaged tests on the extracted interpreter. Run the same checkout suite with the validator's exact interpreter and the established 600-second unittest budget. The checkout stage has no dependency on temporary package cleanup. |

Selected the two-stage validator with a shared unittest command. Non-suite timeouts, package checks, discovery flags, coverage and receipt fields retain their existing contracts. The checkout suite completed in 386.603 seconds in the passing integrated run, which also supports retaining the longer unittest budget. The 20-minute CI job cap and frozen bytes are outside the change. Handling a genuine timeout inside the packaged stage remains a separate recovery concern. [Run evidence](PROGRESS.md#validator-environment-isolation).

## Preserve versioned snapshots

**Existing boundary retained.** Each distributed snapshot is bound to its lineage, manifest, archive digest and recorded evidence. Historical copies of runner, librarian, tests and guides are immutable inputs or artifacts. Replacing them with imports of current source would make old archives unrepeatable and change their validated payload. The source-checkout archive module remains outside every snapshot.

## Preserve distinct controller and scanner policies

**No merger selected for this revision.** The issue controller owns a disposable synthetic worktree and executes a fixed set of checks. The documentation controller owns a bounded run against an existing checkout and verifies claims structurally. Consolidate shared internals only after identifying the stable common contract and reconciling concurrent work. Likewise, the package reader, site/link check and Git content scan make different claims. Their common ZIP or path vocabulary alone is insufficient to justify combining their decisions.

## Decisions held for separate authorization

| Decision | Prerequisite |
| --- | --- |
| New archive lineage or package contract change | Owner-selected version and source, exact compatibility promises and fresh evidence. Do not replace historical bytes in place. |
| Bring the unpublished delivery workbench into this branch | A selected integration base and owner-authorized integration. The separately reviewed workbench is absent from the assigned base. |
| Publish, deploy, promote a candidate, introduce commercial terms or enable provider access | Explicit owner decision for each external effect. Existing local, synthetic and historical evidence cannot authorize it. |
| Replace CLI/file contracts with an authenticated service or shared store | An agreed use case, migration and recovery contract, and scoped principal model. The source preview has no such requirement. |
