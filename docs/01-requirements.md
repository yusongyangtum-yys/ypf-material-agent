# 01 Customer Requirements

> Customer: YPF (Argentine energy company)
> Source: [Innocentive public challenge "Intelligent Materials Traceability and Logistics"](https://www.innocentive.com/challenges/intelligent-materials-traceability-and-logistics/)
> Note: This is a simulated delivery project. Requirements come from the public challenge text. Anything marked **(assumption)** is my own addition for scoping the pilot and would need to be confirmed with the customer in a real engagement.

---

## 1. Problem in one sentence

Many materials have missing, illegible or no identification codes. On site, staff rely on experienced
colleagues to recognise them, record them by hand and validate them afterwards. As a result, system
inventory does not match physical stock, and returns are the worst case.

## 2. Current process

Material lifecycle: receipt → storage → picking → dispatch → transport → delivery → consumption → return.

Today, whenever an unidentifiable material shows up at any of these steps:

1. The operator asks an experienced colleague to identify it, or sets it aside;
2. It is recorded by hand on paper or in Excel;
3. A materials expert validates it later and enters it into the system;
4. Late entry is slow and error-prone, so system inventory drifts away from physical stock.

## 3. Pain points

| Pain point | Impact | Who feels it most |
|---|---|---|
| Missing or illegible material codes | Items can't be identified without people | Warehouse operators |
| Dependence on experienced staff | Knowledge leaves when people leave | Warehouse supervisors |
| Manual entry and after-the-fact validation | Slow, error-prone, rework | Materials experts |
| System vs. physical stock mismatch | Duplicate purchases, lost items | Procurement, finance |
| No complete material master data (images, dimensions, condition) | No reference data for automation | IT |
| Returns are the most chaotic flow | Returned items must be identified, consolidated and reconciled before a decision can be made | Logistics operator Loginter |

## 4. Stakeholders

| Role | What they care about |
|---|---|
| YPF logistics management | Inventory accuracy, lower cost, whether the pilot can scale |
| Loginter (operator of the Buenos Aires logistics hub) | Speed for operators, no extra workload |
| Warehouse operators | Simple tool, usable with gloves and without network |
| Materials experts | Their judgement is captured so they don't validate the same thing twice |
| IT / information security | No bad data written to SAP, clear permissions and audit trail |

## 5. Existing systems and integration boundaries

**Principle: replace no existing system. We only add an "identify + record + push" layer.**

| System | Responsible for | How we integrate |
|---|---|---|
| SAP MM | Material master data, inventory, goods movements | Read: look up material master data. Write: post receipt or return records, only after validation |
| Infor WMS | Storage bins, picking, inbound/outbound | Read: bins and expected stock. Write: push identification events |
| Unigis TMS | Transport orders, in-transit tracking | Read: transport orders, to compare "expected" vs. "received" |

The challenge does not specify interface details for the three systems. This must be confirmed with the customer's IT in a real engagement.

## 6. Hard constraints (explicitly required)

1. **No replacement** of SAP MM, Infor WMS or Unigis TMS.
2. **Offline capable**: connectivity on site is poor, so capture must work offline and sync later.
3. **Confidence + human validation**: uncertain identifications must be flagged and validated or corrected by authorised staff; wrong identifications must never become reference data.
4. **No dependence on an existing complete material database**: the customer doesn't have one.
5. **Auditable with access control**: every record shows who changed it and when.
6. **Returns validated first**: a return must pass validation before it is accepted or any record is updated.
7. **Oil & gas site safety**: devices and operations must meet site safety requirements.

## 7. Pilot scope (assumption)

The challenge only states that the pilot would run at the Buenos Aires logistics hub operated by Loginter, with a USD 20,000 budget. I narrowed the scope to:

- **One site**: Buenos Aires logistics hub
- **One process**: inbound returns (the flow the challenge calls out as most painful)
- **One material category**: pipe fittings and valves (assumption: high volume, similar-looking, easy to confuse)
- **One closed loop**: photo or scan → identify → match against SAP material master → confidence score → low confidence goes to human validation → post return record

Out of scope for the pilot: full transport tracking integration, large-scale master data cleansing, rollout to other warehouses. These go on the roadmap.

## 8. Acceptance KPIs

The challenge lists indicator names but no targets. The targets below are my assumptions and would be agreed with the customer before the pilot starts.

| KPI | How it's calculated | Target (assumption) |
|---|---|---|
| Identification accuracy | Correct identifications ÷ total identifications | ≥ 95% (after human validation) |
| False match rate | Auto-accepted but actually wrong ÷ total auto-accepted | ≤ 1% |
| Human intervention rate | Sent to human validation ÷ total identifications | ≤ 15% |
| Time per item | Average time from photo to completed record | 50% faster than today |
| Automatic attribute capture | Auto-filled fields ÷ required fields | ≥ 70% |
| Offline identification coverage | Identified offline by layers 1–2 ÷ total identifications | ≥ 60% |
| Pending queue turnaround | Average time from queueing to resolution for hard cases once online | ≤ 4 hours |
| Discrepancy detection rate | Detected physical-vs-system discrepancies ÷ actual discrepancies | ≥ 90% |

## 9. Open questions for the customer

1. Which interfaces are available for the three systems today (OData, REST, file import)? What level of write access can we get?
2. How many returned items arrive per day? Which categories are most common?
3. What devices are used on site (phones, PDAs, tablets)? Is taking photos allowed?
4. Who are the "authorised staff"? How many approval levels does validating a record need?
5. Roughly how many material master records exist? Do they have images? How common are duplicate codes?
6. Does information security restrict the use of cloud LLMs? Can data leave the country?
