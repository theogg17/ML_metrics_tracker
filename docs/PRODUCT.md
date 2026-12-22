# Product charter — decisions, not vanity metrics

## Core user question

Should we import product X to Uruguay, in what size/variant and quantity, at what price, given observable competition, cost, demand uncertainty and capital at risk?

## Who benefits

1. Initially: the owner's ecommerce/import feasibility decisions in Uruguay.
2. Later, only if tested: other small importers, sellers and category researchers. Monetization is **not assumed**.

## Decision framework

A product enters the shortlist only after evaluating:
- **Demand signal**: observable trends, listing coverage and defensible interval sales proxies; represent unknown explicitly.
- **Competitive pressure**: distinct sellers, comparable listings, price quantiles, market-share proxy only when volumes can be estimated.
- **Economics**: cost from supplier, shipping and landed duties, local fulfillment, payment/marketplace fees, return losses and taxes as separately configured inputs.
- **Risk**: product compliance, supplier reliability, capital immobilization, seasonality, platform dependence and estimate uncertainty.
- **Operational constraints**: packaging, minimum order quantity, delivery, after-sales.

### Verdicts

- **GO TO PILOT** only when at least one bounded downside scenario is profitable, legal/compliance checks are satisfied, demand evidence is sufficient and payback is plausible.
- **INVESTIGATE** when economics are plausible but important evidence is missing.
- **NO GO** when downside loss is unacceptable, compliance fails or unit economics are negative.
- **INSUFFICIENT DATA** when source coverage cannot support a verdict.

A high rank/trend is *never* equivalent to confirmed sales. Price × counter delta may be a **gross listing-level proxy**, not net GMV, profit or national demand.

## First pilot: vacuum storage bags for clothing

Define exact units (set size, pump included, size, materials) and separate incompatible offers. Collect repeated observations for a small, representative subset. Record the bias from search rank, promoted listings and repeated sellers.

## Success criteria for initial validation

- Authenticated requests succeed for the chosen authorized endpoints.
- Coverage report records numerator and denominator for each critical field.
- Historical snapshots are reproducible; missing data and request failures are visible.
- At least two observation dates allow valid interval comparisons, if sold counters are available.
- One decision memo reports prices, competition, demand uncertainty and explicit landed-cost sensitivities.
- No unsupported claim of total Uruguay demand or verified real sales.

## Non-goals for M0

Production-grade scraping, ML predictions without labels, paid subscriptions, national total addressable market assertions, automatic purchases or inventory ordering.
