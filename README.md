# ML Metrics Tracker

**Uruguay-first marketplace intelligence for import and ecommerce decisions.**

> Status: M0 foundation — source adapters, append-only observations, transparent sales proxies, tests and documentation. No live business claims or validated demand estimates yet.

## The decision we support

**Should we import and sell a specific product in Uruguay, at what price, and under what downside scenario?**

The product is not a dashboard of vanity metrics. It is a decision-support system: discover products, measure observable competition and price behavior, estimate demand only when evidence permits, model unit economics, and explain uncertainty.

Initial case study: **vacuum storage bags for clothes**. The system must generalize to other products after source and data-quality validation.

## Architectural principles

1. **Observation is not estimation.** Persist source, collection time, raw values and access status.
2. **Never turn a missing or bucketed sold count into exact sales.** Estimate only after verifying the field's meaning and continuity.
3. **Evidence before scale.** Prove one product/category, then expand.
4. **Marketplace scope ≠ Uruguay total market.** Results are for observed Mercado Libre coverage only.
5. **Unit economics first.** Profit after landed cost, platform fees, shipping, taxes and returns; unknown cost means no GO verdict.
6. **Respect permissions, quotas, privacy and platform rules.** Official API first. No secret tokens in git, no scraping evasions.
7. **Reproducible and inexpensive.** Python + SQLite for MVP; Postgres and scheduled collection later.

## System flow

```text
Mercado Libre official API (MLU)
   |-- search results / item detail  [observed]
   |-- trends                     [if OAuth authorized]
   v
Source client -> validated raw payload -> normalized listing snapshots
                                      -> SQLite append-only store
                                      -> coverage & quality checks
                                      -> sales signal estimator
                                      -> price/competition analysis
                                      -> landed-cost scenario model
                                      -> decision report/dashboard [later]
```

## Running locally

Requires Python >=3.11.

```bash
python -m pip install -e ".[dev]"
cp .env.example .env
# set MELI_ACCESS_TOKEN in your local environment, never commit .env
mltracker collect --query "bolsas al vacio ropa" --limit 10
mltracker report --query "bolsas al vacio ropa"
pytest
```

Without a token the collection command **fails clearly**; no fabricated fallback data. API access also depends on application authorization and endpoint permissions. A 401/403, 429 or an unavailable field is a source-access limitation, not a zero.

The local database defaults to `data/ml_metrics.sqlite3` (gitignored). Repeat collection on different dates to build a history. `mltracker report` will show observed price summaries and only valid sales deltas, never a claimed category-wide sales volume.

### Supported data and caveats

| Field | Source | Meaning in MVP |
| --- | --- | --- |
| item ID, title, seller, listing URL | Search/detail responses | Identity/discovery, not a canonical product SKU |
| price, currency, status, category | Item response | Snapshot at collection time |
| sold_quantity | Item response, **only if exposed as numeric** | Accumulated listing counter, not proven market sales |
| date_created | Item response if available | Listing creation, not necessarily first product sale |
| trends keywords | /trends/MLU with authorized access | Popularity signal, not units sold |
| daily units | Difference in verified comparable counters | Interval proxy, not exact completed orders |

**Caution:** Listings can be republished, merged, migrated, changed from packs to units, reset, hide sale counts, or reflect returns. Counter decreases are marked unreliable. A listing is not automatically a unique product.

## Milestones

- **M0 (this commit):** architecture, CLI, resilient source client, local snapshots, conservative sales signals, offline tests and CI.
- **M1:** verify actual API accessibility and sample response coverage (with user's own authorized app), record missingness; audit vacuum-bag listings.
- **M2:** product clustering, price distributions, competing sellers, quality flags, reporting.
- **M3:** longitudinal interval sales proxies with coverage and validity thresholds.
- **M4:** landed-cost and profitability scenarios, decision score and explicit NO-GO.
- **M5:** dashboard, scheduled jobs, alerts, export, cross-product generalization.

## Project documentation

- [Product charter and commercial decision rules](docs/PRODUCT.md)
- [System architecture and data contract](docs/ARCHITECTURE.md)
- [Research, risks and evidence gaps](docs/SOURCES_AND_RISKS.md)
- [Development roadmap](docs/ROADMAP.md)

For research and educational use; not affiliated with Mercado Libre.
