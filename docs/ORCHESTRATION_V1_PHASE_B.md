# 🧩 PX4 Orchestration V1 Phase B

Phase B invokes existing deterministic stage comparators on development summaries associated with a single synthetic candidate. A stage observation is associated via the SHA-256 of its structured record. Release observations use the bundle digest. These digests check associations in the supplied fixtures. The caller supplies the summaries, and the digest does not authenticate their origin or contents.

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
| SITL | 🟡 Current success coverage unavailable in the existing comparator |
| Release | 🟢 Candidate evidence and declared blocker inventory summary |

The report retains the structured gate result, source observations and per-adapter diagnostics. Unsupported payloads and comparator disagreements require review when the gate would otherwise find the candidate eligible. A structured blocker takes precedence. The wrapper performs zero inference and grants neither release nor remediation authority.

Run the Phase B tests from the repository root:

```bash
python3 scripts/test_evaluate_orchestration_v1_phase_b.py -v
```

The positive coverage test exercises the existing comparators with constructed summaries. It ends in REVIEW because current SITL success is unsupported. An end-to-end eligible Phase B case requires extending that comparator with a separately tested current SITL contract.
