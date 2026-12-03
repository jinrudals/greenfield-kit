---
version: 1
status: approved
inputs: [vision]
---

# Roadmap — invoice-api

## M1 — MVP: create and fetch an invoice
Entry: vision approved. Exit: a client can create an invoice via the API and download its PDF.

- **R-M1-1** Create an invoice with line items and a per-shop sequential number; refs: V-1, V-3
- **R-M1-2** Download the invoice as PDF; refs: V-1

## M2 — Operations
Entry: M1 exit met. Exit: API is usable by more than one shop safely.

- **R-M2-1** API-key authentication per shop; refs: V-2
- **R-M2-2** Webhook on invoice created; refs: V-2

## Excluded (post-MVP)
- Tax rules per country — needs a legal review first.

## Changelog
- v1: initial roadmap.
