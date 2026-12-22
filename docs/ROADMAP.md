# Execution roadmap — strict evidence gates

## M0 — Foundation (current)

Deliverables: charter, documented architecture and risks, CLI client, SQLite snapshot store, conservative sales signal function, offline tests and CI.

Acceptance: tests pass, no secrets, unauthorized/missing access fails clearly, data remain raw + normalized. **Not yet a working live ingestion or a demand model.**

## M1 — Live source feasibility

Obtain application with correctly scoped Mercado Libre OAuth token; run 1-3 narrowly scoped query tests; document HTTP responses and numeric-field availability (redacting tokens/personally sensitive fields); test trends. Enumerate coverage by category. **Go/no-go gate:** if competitors' counters unavailable, redesign estimation methods rather than assuming sales.

## M2 — Market mapping

Canonical product attributes and pack-unit normalization. De-duplicate sellers and listings; compare unit-consistent prices, shipping and rankings; samples by queries/categories and bias report.

## M3 — Time series

Daily snapshots after authorization and API access verification. Capture ingestion errors and schema changes, monitor missingness, quantify counter resets; only estimate interval units if justified. Store effective observation windows.

## M4 — Commercial economics

Reusable landed-cost calculator for Uruguay (supplier quote, freight, applicable import regime, duties, VAT, platform commission, payment, shipping, damage/returns); define GO/NO-GO sensitivity and break-even units.

## M5 — Productized experience

Dashboard, reports, scheduled collection with secret management, alerts and cost cap. Scale source sampling only if terms and quota permit.

## Project management

Keep technical and commercial issues in GitHub, tie each change to a user decision, and require every estimate to state its scope, date, source and limitations.
