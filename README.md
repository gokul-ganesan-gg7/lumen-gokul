# Lumen Logistics — Operating Standards

This repository documents a baseline for safe, traceable logistics operations.
The rules below are internal working standards, not a certification or a
substitute for legal advice. Operations owners must review them against local
law, customer contracts, carrier requirements, and the type of cargo handled.
Applicable legal and safety requirements always take precedence.

## Operating rules

1. **Accept complete orders.** Record the shipper and receiver, service level,
   cargo description, package count, dimensions and weight when available,
   handling requirements, and delivery details before planning a shipment.
   Hold incomplete or conflicting orders for clarification.
2. **Maintain shipment identity and traceability.** Assign each shipment a
   unique ID and use it consistently on operational records. Use GS1 identifiers
   and a Serial Shipping Container Code (SSCC) where applicable and supported.
   Record custody transfers and status events with an actor, location, and
   timestamp, including the time zone (ISO 8601 format is recommended).
3. **Check received cargo.** Verify package count, labels, and visible
   condition against the shipment record. Record discrepancies promptly and
   place affected cargo on hold until an authorized person decides how to
   proceed. Never mark cargo received without the required check.
4. **Control storage and inventory.** Record every put-away, move, pick, and
   dispatch against the shipment or inventory ID and storage location. Restrict
   access as appropriate and follow product-specific segregation and
   environmental requirements.
5. **Complete dispatch checks.** Confirm the picked cargo, labels, required
   documents, vehicle suitability, capacity, and load securement before
   departure. Only trained and authorized personnel may perform assigned
   inspections or release a load.
6. **Protect people and cargo in transit.** Follow approved transport plans
   and applicable operating rules. Report delays, damage, loss, unsafe
   conditions, and custody exceptions promptly through the designated
   escalation process. Do not conceal or overwrite an exception.
7. **Verify delivery.** Record delivery time and location, delivered quantity
   and condition, and proof of delivery (POD) required by the service
   agreement. Collect signatures or images only when authorized, and handle
   them as personal or customer data.
8. **Handle regulated or exceptional cargo carefully.** Do not accept,
   store, or transport dangerous or otherwise regulated goods unless the
   operation, equipment, documentation, and personnel meet the applicable
   requirements. Stop and escalate uncertain cases to a qualified owner.
9. **Protect operational data.** Collect only information needed to perform
   the service, limit access to authorized roles, use approved systems, and
   retain or dispose of records according to the applicable retention rules.
   Do not put credentials or sensitive customer data in this repository.
10. **Improve from evidence.** Review on-time performance, inventory accuracy,
    damage/loss, incident response, and POD completeness. Assign corrective
    actions to an owner and track them to closure.

## Reference frameworks

Use the current editions and applicable scope as guidance; listing a framework
does not mean Lumen Logistics is certified or compliant:

- **GS1** identification and logistics labels, including SSCC where applicable.
- **ISO 9001** quality management principles.
- **ISO 28000** security and resilience management systems.
- **ISO 45001** occupational health and safety management systems.
- **ISO 8601** date and time representation for interoperable event records.

## Operational flowchart

```mermaid
flowchart TD
    A[Receive order] --> B{Required details complete?}
    B -- No --> C[Hold and request correction]
    C --> A
    B -- Yes --> D[Assess cargo, service, and capacity]
    D --> E{Safe and authorized to accept?}
    E -- No --> F[Decline or escalate for review]
    E -- Yes --> G[Assign shipment ID and plan movement]
    G --> H[Receive and scan cargo]
    H --> I{Count and condition match?}
    I -- No --> J[Hold affected cargo, record discrepancy, notify owner]
    I -- Yes --> K[Store, pick, pack, and verify]
    K --> L[Check documents, vehicle, and load securement]
    L --> M{Dispatch checks passed?}
    M -- No --> N[Hold dispatch and resolve findings]
    N --> L
    M -- Yes --> O[Dispatch and record custody]
    O --> P[Track milestones and escalate exceptions]
    P --> Q[Verify delivery and capture required POD]
    Q --> R[Close shipment and review performance]
```

## Operational block diagram

```mermaid
flowchart LR
    Sender[Sender / Customer] --> OMS[Order Management]
    OMS --> WMS[Warehouse Management]
    WMS --> Dispatch[Dispatch]
    Dispatch --> TMS[Transport Management]
    TMS --> Carrier[Carrier / Fleet]
    Carrier --> Receiver[Receiver]
    Carrier --> Events[Tracking, custody, and POD events]
    Events --> TMS
    TMS --> Updates[Customer status updates]
    TMS --> Records[Operational records and reporting]
```

## Logical integration wiring diagram

This is a logical system/data-flow diagram, not an electrical wiring plan.
Integrations must use approved interfaces, access controls, and data contracts.

```mermaid
flowchart LR
    OMS[Order Management] -->|Accepted order and shipment ID| WMS[Warehouse System]
    WMS -->|Inventory, pick, and ready-to-ship events| TMS[Transport System]
    TMS -->|Dispatch instructions and shipment reference| FLEET[Carrier / Fleet System]
    FLEET -->|Location, milestone, custody, and POD events| GATEWAY[Integration Gateway]
    GATEWAY -->|Validated events| TMS
    TMS -->|Shipment status| OMS
    TMS -->|Approved notifications| CUSTOMER[Customer]
    OMS --> AUDIT[Access-controlled audit records]
    WMS --> AUDIT
    TMS --> AUDIT
    GATEWAY --> AUDIT
```

## Repository examples

- `order.py` prints sample sales orders with related purchase orders and
  invoices.
- `order_status.ts` defines order statuses and sample orders, and exports
  `getOrdersByStatus` and `processingOrders`.
- `order_status.js` is the runnable JavaScript version of the order-status
  example.

### Requirements and run instructions

- Python 3 for `order.py`.
- Node.js and npm for the JavaScript and TypeScript examples.
- The TypeScript compiler (`tsc`) to type-check `order_status.ts`.

Run the examples from the repository root:

```sh
python order.py
node order_status.js
```

Type-check the TypeScript source:

```sh
tsc --noEmit --target ES2020 --module ES2020 order_status.ts
```

To run the TypeScript source directly, use `tsx` through npm:

```sh
npx --yes tsx order_status.ts
```

## Tech-M Banking Project

The standalone [Tech-M Banking Project](Tech-M%20Banking%20Project/README.md)
is an educational Python simulation. It keeps accounts in memory only and
does not connect to banks or process real money.

Start the local FastAPI browser app from the repository root:

```sh
python -m pip install -r "Tech-M Banking Project/requirements.txt"
python -m uvicorn web:app --reload --app-dir "Tech-M Banking Project"
```

Then open `http://127.0.0.1:8000`. The app has no authentication and is for
local demonstration only. Account data is cleared when the server restarts.

Run the console version:

```sh
python "Tech-M Banking Project/main.py"
```

Run its tests:

```sh
python -m unittest discover -s "Tech-M Banking Project" -p "test_*.py" -v
```
