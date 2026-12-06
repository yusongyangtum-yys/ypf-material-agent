# 02 Process Flows and System Boundaries

> Three diagrams: how it works today, how it will work, and how our system divides work with the customer's existing systems.
> Diagrams are written in Mermaid, which GitHub renders automatically.

---

## Diagram 1: Current process (inbound returns)

Red marks pain points: manual, slow, error-prone.

```mermaid
flowchart TD
    A["Returned material arrives at hub"] --> B{"Label readable?"}
    B -- "Yes" --> C["Scan, look up SAP material number"]
    B -- "Missing or illegible" --> D["Ask experienced staff to identify"]
    D --> E["Record by hand or in Excel"]
    E --> F["Materials expert validates later"]
    F --> G["Enter into SAP afterwards"]
    C --> H["Update WMS storage bin"]
    G --> H
    H --> I["System stock may not match physical stock"]

    classDef pain fill:#fde2e2,stroke:#c0392b,color:#000
    class D,E,F,G,I pain
```

## Diagram 2: Target process (pilot loop)

Green marks the new Agent steps. Orange marks human validation, which keeps bad data out of SAP.

```mermaid
flowchart TD
    A["Returned material arrives at hub"] --> B["Operator takes photo or scans"]
    B --> C["Identify: barcode → nameplate text → multimodal LLM"]
    C --> D["Match SAP material master, return candidates with confidence"]
    D --> E{"Confidence ≥ threshold?"}
    E -- "Yes" --> F["Auto-accept"]
    E -- "No" --> G["Send to materials expert to confirm or correct"]
    G --> F
    F --> H["Post return record to SAP, push inbound event to WMS"]
    H --> I["Write audit log"]
    G -. "Confirmed results improve matching" .-> D

    classDef agent fill:#e2f5e9,stroke:#27ae60,color:#000
    classDef human fill:#fff1d6,stroke:#e67e22,color:#000
    class C,D,F agent
    class G human
```

Without network, steps B to D run locally on the device and results are held until sync (implemented in Stage 4).

## Diagram 3: System boundaries

The middle group is what this project builds. The customer's existing systems on the right are **not replaced**; we only read from and write to them through interfaces.

```mermaid
flowchart LR
    subgraph Field["Field"]
        U["Operator phone / PDA<br/>offline cache + sync queue"]
        X["Materials expert<br/>validation UI"]
    end

    subgraph Ours["Our system (this project)"]
        R["Identification service<br/>barcode / OCR / multimodal"]
        AG["Agent orchestration<br/>LangGraph"]
        M["Material matching<br/>hybrid search"]
        L["Audit log"]
    end

    subgraph Client["Customer systems (not replaced)"]
        SAP["SAP MM<br/>material master, inventory"]
        WMS["Infor WMS<br/>bins, inbound/outbound"]
        TMS["Unigis TMS<br/>transport orders"]
    end

    U --> R
    R --> AG
    AG --> M
    M -- "read master data" --> SAP
    AG -- "low confidence" --> X
    X -- "validation result" --> AG
    AG -- "post return record" --> SAP
    AG -- "push inbound event" --> WMS
    AG -- "look up expected items" --> TMS
    AG --> L
```

## Interface overview

| Direction | System | Purpose | Read / write |
|---|---|---|---|
| Us → SAP MM | Look up material master data | Find candidate materials | Read |
| Us → SAP MM | Post return record | Only after auto-accept or human validation | Write |
| Us → Infor WMS | Push inbound event | Update storage bin | Write |
| Us → Unigis TMS | Look up transport order | Compare expected vs. received | Read |

Every write goes through a confidence check or human validation and is recorded in the audit log.

## Offline operation: layered degradation

Sites often have no network, so cloud LLMs are unavailable. Identification is therefore layered: **earlier layers are cheaper and work offline**, and each layer only hands over what it can't handle.

| Layer | Method | Needs network? | Handles |
|---|---|---|---|
| 1 | Barcode / QR code scan | No | Items with intact labels |
| 2 | On-device OCR of nameplate text, matched against cached master data | No | Items with blurred labels but readable text |
| 3 (optional) | Small local model on an edge device | No | Simple visual classification |
| 4 | Cloud multimodal LLM + Agent matching | Yes | Unlabelled items that can only be identified by appearance |

```mermaid
flowchart TD
    A["Photo or scan"] --> B{"Barcode readable?"}
    B -- "Yes" --> OK["Match cached master data locally, hold result"]
    B -- "No" --> C{"Local OCR finds a match?"}
    C -- "Yes" --> OK
    C -- "No" --> Q["Put photo in pending queue"]
    OK --> S{"Online?"}
    Q --> S
    S -- "No" --> W["Keep on device, wait for network"]
    W --> S
    S -- "Yes" --> LLM["Send queued hard cases to cloud LLM + Agent"]
    S -- "Yes" --> SYNC["Sync identified results"]
    LLM --> H["Low confidence goes to human validation"]
    SYNC --> H2["Write to SAP / WMS, record audit log"]
    H --> H2
```

Key points:

- **Offline does not mean unusable. It means "identify what you can, photograph and queue the rest."** Operators are never blocked by the network.
- The device caches master data for the pilot categories (fittings, valves) for layer 2 matching. The cache must be refreshed regularly.
- Offline results are **never written directly to SAP**. They are held locally, synced once online, and conflicts are resolved (e.g. two people giving different results for the same item).
- KPIs therefore track "offline identification coverage" separately from final accuracy once online; see section 8 of the requirements document.
