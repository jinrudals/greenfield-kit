---
version: 1
status: approved
inputs: [vision, roadmap]
---

# Architecture — invoice-api

Decisions are recorded as ADRs in `adr/`. Sized for M1; M2 adds an auth layer
in front of the same service.

## Context

```mermaid
C4Context
  Person(dev, "Shop backend", "Calls the API")
  System(api, "invoice-api", "Creates invoices and PDFs")
  Rel(dev, api, "HTTPS JSON")
```

## Containers

```mermaid
C4Container
  Person(dev, "Shop backend")
  Container(svc, "API service", "Python/FastAPI", "Validation, numbering, PDF rendering")
  ContainerDb(db, "Database", "PostgreSQL", "Invoices and per-shop counters")
  Rel(dev, svc, "HTTPS JSON")
  Rel(svc, db, "SQL")
```

## Decisions
- ADR-001 — numbering: database sequence per shop, allocated in the insert transaction.

## Changelog
- v1: initial architecture.
