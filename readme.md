# YPF Material Identification & Traceability Agent (FDE Simulated Delivery)

> Status: Stage 0 complete, Stage 1 (simulated customer systems) in progress

## What this is

A portfolio project approached from a Forward Deployed Engineer (FDE) perspective. It treats YPF's public
challenge "Intelligent Materials Traceability and Logistics" as a simulated customer engagement:
starting from requirements analysis and building toward an Agent prototype that integrates with
the customer's ERP (SAP MM), warehouse system (Infor WMS) and transport system (Unigis TMS),
works offline, and uses confidence scoring with human validation.

## Roadmap

| Stage | Scope | Status |
|---|---|---|
| 0 | Customer requirements analysis | Done |
| 1 | Simulated SAP / WMS / TMS environment | In progress |
| 2 | Material identification (barcode, OCR, multimodal model) | Not started |
| 3 | LangGraph orchestration and master data matching | Not started |
| 4 | Offline support and field client | Not started |
| 5 | Evaluation and guardrails | Not started |
| 6 | Extensions: master data governance, inventory reconciliation | Not started |

## Repository layout

- `mock_sap/`: mock SAP MM material master API (FastAPI)
- `docs/01-requirements.md`: customer requirements (pain points, integration boundaries, hard constraints, pilot scope, KPIs)
- `docs/02-process-and-architecture.md`: current and target process flows, system boundary diagram, offline degradation design
- `docs/learning-log.md`: notes on building this project from scratch

## Run locally

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows; on macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn mock_sap.main:app --reload
```

Then open http://127.0.0.1:8000/docs
