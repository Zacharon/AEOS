# Public setup source map

This map starts at revision `1100a254c777c106071dd974e40a88c3fd10fbfe`. The [package architecture](../ARCHITECTURE.md), [stack](../STACK.md), [runner guide](../RUNNER.md) and [knowledge model](../KNOWLEDGE-MODEL.md) describe the workflow. This map identifies the modules that implement it, the authority of their files and the maintenance seams in the source checkout. See [progress](PROGRESS.md), [decisions](DECISIONS.md) and the [optimization pool](OPTIMIZATION-POOL.md).

## Product requirements and authority

- Independent builders can set up a local vault, route to a project, bound what an assistant sees and writes, record evidence and resume from files. The setup has a deterministic synthetic first run. The handoff works with a person or a file-capable assistant using the same file contracts.
- Selected context, source hashes, results, actual changes, mechanical checks, independent review and owner acceptance carry distinct authority. Stale or missing input requires reconciliation. A proposed writeback and a pending knowledge proposal grant no write permission.
- Bronze preserves raw source and provenance. Silver records a proposal, sources and verification. Only the exact owner decision plus applicable checks and a covered Git checkpoint can authorize Gold application. A demo stops at pending Silver.
- The public checkout contains neutral reusable material. The distribution directories and their matching downloads are immutable versioned snapshots. Public.4 is the README-selected source preview. The separately named historical candidate derives from public.2 and must keep its own identity. Only `site/` is the publication root. Release, deployment, commercial terms, pricing, support and integrations are owner decisions. [Repository instructions](../../AGENTS.md), [candidate history](../PACKAGE-CANDIDATE.md).

## Dependencies

Arrows point from the consumer to the dependency. The package subtree names below are relative to [public.4](../../distribution/agentic-engineering-os-2026.10.17-public.4/README.md).

```text
site/index.html -> style.css, preview.js, site guides, receipts, downloads
site first-run guide -> packaged first-run contract (documentation link)
issue_handoff.py -> public.4 manifest check, packet scaffolder, handoff, rationale, Git
documentation_workflow.py -> public.4 handoff, rationale, Git identity
public.4 demo.py -> check_package, Librarian CLI, packet scaffolder, handoff CLI
handoff.py complete -> code_rationale.py -> handoff validation primitives
Librarian -> source/proposal schemas, artifact_ledger -> execution_contract
validate_candidate.py -> build_candidate -> package_archive
validate_candidate.py -> package_archive, extracted candidate CLI and tests, checkout test suite
build_public4.py -> package_archive, frozen public.3
build_candidate.py -> frozen public.2
check_public_boundary.py -> Git tracked paths/history, bounded ZIP/text scanning
```

Handoff and rationale form one intentional late-import cycle. Ordinary bundle commands avoid the rationale dependency until `complete`. The weekly or session loop in the method documentation is a human process. The checkout has no backend server, model scheduler, network API, central cache or shared runtime database. The direct import from the public.4 builder into the historical candidate validator existed at the base revision. The [archive decision](DECISIONS.md#shared-archive-operations) replaces it with a dependency on a leaf module.

## Source checkout modules

| Path or module | Responsibility, callers and state output |
| --- | --- |
| [site/index.html](../../site/index.html), [style.css](../../site/style.css), [preview.js](../../site/preview.js) | Landing page, shared static design rules and a deliberately synthetic tab UI. The script owns only in-page selection, focus and ARIA state. The landing page, first-run, verification and source pages share the stylesheet. |
| [site/first-run.html](../../site/first-run.html) | Human setup commands and continuation. The guide contract is checked against the frozen first-run guide by `tests/test_setup_instructions.py`. |
| [site/verification.html](../../site/verification.html), `site/verification*.json`, `site/downloads/` | Human evidence view, versioned static JSON and immutable downloads. The JSON receipts describe specific historical checks. They are neither current telemetry nor live acceptance. |
| [site/sources.html](../../site/sources.html), [site/architecture.html](../../site/architecture.html), `site/floorplan.html` | Attribution, a standalone HTML/CSS/inline-SVG architecture companion and a separate exported Floorplan. The Floorplan represents an older source revision and includes upstream-derived content. Inventory and links cover those boundaries. Its bundled implementation is outside the maintenance set. |
| [issue_handoff.py](../../prototypes/issue_handoff/issue_handoff.py) | **Source prototype.** `inspect-export` inventories a local issue export without granting execution. `prepare`, `handoff`, `synthetic-worker`, `acceptance` and `verify` coordinate the frozen package and Git on a fixed synthetic fixture. The controller owns snapshots, event records and receipts. The worker writes a narrow candidate result and artifact set. The fixture and receipt live alongside the source module. [Prototype contracts](../../prototypes/issue_handoff/README.md). |
| [documentation_workflow.py](../../prototypes/issue_handoff/documentation_workflow.py) | **Source prototype.** `lint` selects active context, `history` reads explicitly historical context, `prepare` freezes source and controller hashes plus scoped baseline, and `check` and `verify` compare current inputs and the returned artifact set. The controller owns the external run directory. The operator reruns prescribed checks separately. `documentation-task.md` supplies synthetic packet policy. [Workflow contract](../DOCUMENTATION_PR_WORKFLOW.md). |
| [WORKER_CONTRACT.md](../../prototypes/issue_handoff/WORKER_CONTRACT.md) | Shared return and rationale instructions checked by bytes before use. The actual frozen validators still own schema and integrity rules. |
| [build_candidate.py](../../scripts/build_candidate.py) | Historical candidate recipe, exact FIRST_RUN patch and in-memory output construction. The CLI either checks byte equality or exclusively creates outputs for its version. |
| [build_public4.py](../../scripts/build_public4.py) | Public.3 lineage check, bounded source transformations for compatibility and creation or byte checking of the public.4 archive, manifest, receipt and site download. The recipe owns its version, source hash, payload edits, labels and paths. |
| [package_archive.py](../../scripts/package_archive.py) | Shared byte-level SHA-256, deterministic ZIP serialization, member/manifest checking and validated extraction. The two builders and historical validator use it. It performs no release selection or journey orchestration. |
| [validate_candidate.py](../../scripts/validate_candidate.py) | Historical Windows journey, extraction, expected failure reproduction, candidate test suites and local link/privacy checks. The package stage owns its temporary environment. The source suite runs on the validator's interpreter after package cleanup. Optional JSON receipt includes observed subprocess evidence. |
| [check_public_boundary.py](../../scripts/check_public_boundary.py) | Publication-boundary guard on tracked files and reachable blobs, with bounded ZIP inspection. Produces scan counts and categorized findings. It has a different coverage contract from the archive reader and the curated local link checker. |
| [tests](../../tests), `scripts/test_check_public_boundary.py` | `test_distribution.py` covers byte identity, build dependencies and extraction. `test_inline_images.py` checks the reviewed Floorplan exception. `test_setup_instructions.py` covers the first-run entrypoints. `test_issue_handoff.py` and `test_documentation_workflow.py` exercise their respective controllers. Scanner tests cover worktree/history discovery and marker behavior. Package unittest suites are tracked with each snapshot. |
| [CI workflows](../../.github/workflows) | `validate.yml` runs the historical Windows candidate validator on CPython 3.14.5. `boundary.yml` runs tracked-content and history checks on its configured Ubuntu runner. `issue-handoff.yml` defines Windows and Ubuntu, Python 3.11 and 3.14.5, on synthetic prototypes and selected public.4 contracts. Definition of a job or a local pass supplies no hosted result. |
| [Repository skills](../../.agent/README.md), `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` | Local tool-neutral operator guidance and roles with short provider entrypoints. They do not dispatch anything or confer system permissions. |
| [Templates](../../templates), `docs/`, `.gitignore`, `.gitattributes`, `LICENSE` | Neutral project, context, packet, decision, review and session scaffolds. Docs include workflows, research/source credits and historical evidence. Git settings govern text treatment and which local outputs stay outside version control. License and terms are versioned documents. |

## Frozen public.4 modules

| Package path | Boundary and calls |
| --- | --- |
| `scripts/check_package.py` | Manifest file set, content size/hash and package path checks. Called by the first-run operator, `demo.py`, the issue controller and its CI job. |
| `scripts/demo.py` | Creates a new disposable synthetic vault, composes the Librarian, scaffolder and handoff subprocesses, then writes continuable evidence. Owns `RESULT.json` and continuation guidance in the new output. Refuses an existing destination. |
| `vault/00_SYSTEM/AGENTIC_LIBRARIAN/librarian.py` and `schemas/` | `ingest`, `propose`, `verify`, `apply`, `rollback`, `archive`, `status`, `inbox` and `doctor`. Owns Bronze registry/source, Silver proposal and artifact files, and decision views derived from those files. A covered Git checkpoint and fresh verification bind conditional Gold effects. The source and proposal schemas validate persisted records. |
| `vault/kernel/artifact_ledger.py`, `execution_contract.py` | Local append-only JSONL evidence API and shared lifecycle, risk and verification vocabulary. The Librarian is the observed live caller in this snapshot. These modules do not provide locking, a service or trusted identity. |
| `vault/09_TOOLS/agent_runner_v1/scripts/build_task_packet.py` | Reads the named project and vault routing records and exclusively writes a Markdown draft. The demo, issue prototype and human runbook invoke it. Scaffolding is separate from approval. |
| `vault/09_TOOLS/agent_runner_v1/unified_handoff/handoff.py` | Parses task packet contracts and selected inputs. `build` creates the bounded bundle, `check` rehashes live context, `validate-result` checks the JSON return and `review` reports freshness and evidence availability. `complete` also checks actual change rationale. Consumers include both source prototypes and the demo. |
| `vault/09_TOOLS/agent_runner_v1/unified_handoff/code_rationale.py` and `CODE_RATIONALE.md` | Owns scoped inventory/snapshot, delta comparison and validation of required path coverage and reference bytes. Called by `handoff.py complete` and both prototypes. It can verify that evidence corresponds to bytes. A reviewer assesses its meaning. |
| `vault/AGENTS.md`, `CONTEXT.md`, `00_SYSTEM/*`, `01_PROJECTS/Sample/*`, `08_TEMPLATES/*` | Manual router, priority queue, index, synthetic project facts and template. The user/controller owns current project records. Assistant handoff carries only explicitly selected snapshots of those facts. |
| `config/adapters.json`, `requirements.txt`, `MANIFEST.json`, `examples/` | Manual transport descriptors, dependency pins, exact payload inventory and synthetic input. The runtime does not execute the transport configuration. The package pins PyYAML and jsonschema. |

## State, failure and authority

- **Storage and UI.** Durable records are Markdown, JSON, JSONL, copied evidence and Git checkpoints. ZIPs are distribution containers. DOM state is ephemeral. The project index, state and next actions are operator-maintained. Runs and drafts have orthogonal state and should never override those records by implication.
- **Errors and retries.** Command exit codes, explicit refusal messages and receipts carry observed outcomes. The issue controller records a start marker and final command outcome with captured streams or timeout classification. Documentation preparation uses a new output directory and binds its controller metadata, selected inputs, source revision and baseline to later checks. Reissuing on drift requires a fresh run. No global retry service interprets failure as success.
- **Permissions.** Packet grants and filesystem checks are local application checks. Controller records are trusted within the run and require actual access separation. Hashes demonstrate identity relative to a trusted value. They supply no login or authenticated grant. The only execution context tested here is local and synthetic.
- **Toolchain and external interfaces.** User and agent interfaces use documented Python CLIs and files. PowerShell documents the Windows setup. Git provides a local checkpoint and disposable worktree in applicable flows. Site outputs are static HTML, CSS, JS, SVG, receipts and downloads. There is no API client configuration, secrets requirement or provider login in the demo.

## Inventory and evidence boundaries

Git enumerates 299 paths at the base. The [coverage and check record](PROGRESS.md) accounts for each root group. Current package runtime was read at module boundaries. Other package revisions were inventoried by tracked tree, lineage and stored artifact contracts. Historical snapshots and exported Floorplan internals were excluded from source edits and exhaustive module diffs. The [pool](OPTIMIZATION-POOL.md) records remaining evidence gaps, concurrent work and decisions that would require new lineage or owner authorization.

| Distribution snapshot | Tracked paths under `distribution/` | Role in this checkout |
| --- | --- | --- |
| Public.1 | 37 unpacked files and one ZIP | Earliest retained baseline and historical download. |
| Public.2 | 42 unpacked files and one ZIP | Input to the historical repair recipe and its expected original first-run refusal. |
| Public.3 | 43 unpacked files and one ZIP | Frozen public.2 allowlist plus selected overlays. Byte-pinned input to the public.4 recipe. |
| Public.4 candidate.1 | 42 unpacked files, ZIP and digest record | Unpublished public.2-lineage candidate exercised by `validate_candidate.py`. |
| Public.4 | 43 unpacked files, ZIP and digest record | Current source preview derived from public.3. The two source prototypes use its frozen runner. |
