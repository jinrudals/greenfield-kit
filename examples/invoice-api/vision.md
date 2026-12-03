---
version: 1
status: approved
---

# Vision — invoice-api

## Problem
Small online shops issue invoices by hand in spreadsheets, which is slow and error-prone.

## Items
- **V-1** Create an invoice for an order and get it as a PDF through an HTTP API.
- **V-2** Primary user: a shop's backend developer integrating invoicing into an existing store.
- **V-3** Success: p95 invoice creation under 500 ms; zero duplicate invoice numbers per shop.

## Non-goals
- Payment processing.
- A web UI for end customers.

## Changelog
- v1: initial vision.
