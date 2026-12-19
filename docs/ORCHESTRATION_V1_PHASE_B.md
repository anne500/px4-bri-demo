# 🧩 PX4 Orchestration V1 Phase B

Phase B invokes existing deterministic stage comparators on development summaries associated with a single synthetic candidate. A stage observation is associated via the SHA-256 of its structured record. Release observations use the bundle digest. A current SITL observation also supplies the run record ID, candidate ID, source and artifact digests, and four boolean checks for lifecycle, observation coverage, cleanup, and manifest verification. These digests check associations in the supplied fixtures. The caller supplies the summaries, and the digest does not authenticate their origin or contents.

```mermaid
flowchart LR
    E["📦 Candidate bundle"] --> G["🛡️ Structured gate"]
    G -->|"BLOCKED or REVIEW"| D["📋 Final disposition"]
    G -->|"Eligible for review"| A["🧩 Read-only stage adapters"]
    S["📄 Bound observation summaries"] --> A
    A -->|"Unsupported or unconfirmed"| R["REVIEW"]
    A -->|"All confirmed"| P["ELIGIBLE_FOR_REVIEW"]
    R --> D
    P --> D
    classDef gate fill:#dbeafe,stroke:#2563eb,color:#172554
    classDef adapter fill:#ede9fe,stroke:#7c3aed,color:#2e1065
    classDef review fill:#fef3c7,stroke:#d97706,color:#451a03
    classDef eligible fill:#dcfce7,stroke:#16a34a,color:#052e16
    class E,G gate
    class S,A adapter
    class R review
    class P eligible
```

| Adapter | Coverage in the synthetic candidate test |
| --- | --- |
| Integration | 🟢 Current inventory, clean tree and manifest |
| Build | 🟢 Successful exit and matching executable and SBOM hashes |
| Regression | 🟢 Run identity, 179 required tests and result manifest |
| SITL | 🟢 Current lifecycle, observation coverage, cleanup and manifest checks |
| Release | 🟢 Candidate evidence and declared blocker inventory summary |

The report retains the structured gate result, source observations and per-adapter diagnostics. Unsupported payloads and comparator disagreements require review when the gate would otherwise find the candidate eligible. A structured blocker takes precedence. The wrapper performs zero inference and grants neither release nor remediation authority.

Run the Phase B tests from the repository root:

```bash
python3 scripts/test_evaluate_orchestration_v1_phase_b.py -v
```

A complete synthetic candidate confirms all five adapters and reaches `ELIGIBLE_FOR_REVIEW`. Identity mismatches, incomplete checks, and failed observation checks return `REVIEW` when the structured gate would otherwise find the candidate eligible. An independently confirmed structured SITL failure returns `BLOCKED`.


## 📋 Phase B completion checklist

- [x] Introduce read-only adapters and retain the original structured gate result, input observations, and per-adapter diagnostics.
- [x] Exercise the Integration, Build, Regression, SITL, and Release adapter paths on a single synthetic candidate. Current SITL success still routes to `REVIEW`.
- [x] Record successful hosted repository checks for the initial draft. [PR workflow run](https://github.com/anne500/px4-bri-demo/actions/runs/50140705921)
- [x] **Define and test the current SITL evidence contract.** Require an observation for the assessed run, source revision, and artifact, with lifecycle acceptance, observation coverage, cleanup, and manifest verification. Exercise supported success, confirmed failure, missing evidence, and wrong-run evidence.
- [ ] Define supported inputs for each adapter and reject unsupported shapes. Exercise wrong candidate/source/artifact, stale or historical observations, conflicting records, and untrusted text. Verify comparator output cannot override a structured blocker or supply release authority.
- [x] Add an offline command and a separately versioned Phase B fixture set with reference outcomes. Include one fully supported `ELIGIBLE_FOR_REVIEW` case, a `BLOCKED` case with missing observations, and `REVIEW` cases for incomplete or unsupported evidence. Preserve the Phase A schema, cases, and references.
- [ ] Verify deterministic replay, dependency reporting, input and audit retention, zero inference, and zero release or remediation authorization. Report adapter coverage, disposition counts, false eligibility, and blocker recall with denominators.
- [ ] Verify both suites on the final PR revision and link the check and evidence record. The dedicated workflow and research checks both passed on the initial replay revision ([offline](https://github.com/anne500/px4-bri-demo/actions/runs/50424348593), [research](https://github.com/anne500/px4-bri-demo/actions/runs/50424348614)).
- [ ] Update the README and roadmap. Keep the color-coded architecture diagram, add a decision-flow view that shows blocker precedence, and publish a GitHub-friendly coverage chart and disposition chart from verified results. Pair colors and emojis with text labels and add alt text to chart images.
- [ ] Review the final diff, test evidence, and rendered visuals. Move the draft PR to review after those checks.

Live Qwen and LangGraph parity are Phase C. ReleaseTruth runtime integration is Phase D.

## 📊 Current synthetic coverage

**5/5 adapters confirmed** for the complete synthetic candidate in the local regression suite.

```mermaid
flowchart TD
    G{"Structured gate decision"} -->|"Confirmed blocker"| B["🟥 BLOCKED"]
    G -->|"Evidence unresolved"| R["🟨 REVIEW"]
    G -->|"Eligible"| A{"All five adapters confirm?"}
    A -->|"Yes"| E["🟩 ELIGIBLE_FOR_REVIEW"]
    A -->|"No"| R
    classDef blocked fill:#fee2e2,stroke:#dc2626,color:#450a0a
    classDef review fill:#fef3c7,stroke:#d97706,color:#451a03
    classDef eligible fill:#dcfce7,stroke:#16a34a,color:#052e16
    class B blocked
    class R review
    class E eligible
```

The local test methods cover the complete candidate, missing inputs with a structured blocker, wrong bindings and malformed payloads, incomplete SITL observations, and a structured SITL failure. These are synthetic development checks.

## 📈 Phase B V1 offline replay

Run `python3 scripts/replay_orchestration_phase_b.py --summary` for the counts, or omit `--summary` for case traces and input records. [Versioned synthetic fixtures](../evaluation/orchestration-v1-phase-b-fixtures.json)

| Disposition | Synthetic cases | Count |
| --- | --- | ---: |
| 🟩 Eligible for review | 🟩 | 1 |
| 🟨 Review | 🟨🟨🟨🟨🟨 | 5 |
| 🟥 Blocked | 🟥 | 1 |

Local development replay matched **7/7** expected dispositions and **7/7** deterministic reruns. False eligibility was **0/6** and blocker recall was **1/1**. Seven adapter regression methods also passed, including dependency propagation and structured blocker precedence. [Machine-readable local summary](../evidence/orchestration-phase-b-v1-summary.json). These variations reuse one synthetic Phase A candidate; the counts describe development conformance on related cases.
