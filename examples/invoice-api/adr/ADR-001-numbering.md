---
version: 1
status: accepted
---

# ADR-001 — Numbering: per-shop counter row, locked in the insert transaction

## Context
V-3 requires zero duplicate invoice numbers per shop under concurrent requests.

## Options
1. Counter row per shop, `SELECT ... FOR UPDATE` in the insert transaction — gap-free, serialises per shop.
2. One database sequence per shop — fast; gaps on rollback and sequence per tenant to manage.
3. UUID only, number assigned later by a batch job — no contention; numbers not available immediately.

## Decision
Option 1. Gap-free numbers matter for invoices and per-shop write rates are low.
