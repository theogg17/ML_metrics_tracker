# Architecture and data contract

## Constraints

Start lean: Python 3.11+, requests, SQLite, pytest. Postgres/Streamlit only after a working source contract and real evidence.

### Layers

1. **Source adapter** (`api.py`): official API, OAuth bearer token from environment, timeouts, limited retries for transient failures and 429, descriptive non-success errors.
2. **Data collection** (`cli.py`): discovery by MLU search, per-ID detailed retrieval. A run persists only if at least one detail request succeeds. Partial failures are logged to stderr and require future run-quality tracking.
3. **Raw and normalized layer** (`store.py`): append-only observations keyed by collection-run and listing ID; raw JSON preserved for schema evolution; queries linked to runs.
4. **Data quality and inference** (`metrics.py`): sales delta disabled unless counter semantics are explicitly validated; missing is not zero.
5. **Decision intelligence** (future): product normalization, market segmentation, costs, scenario analysis and explainability.
6. **Presentation** (future): dashboard + export + decision memo.

### Basic entities

- **runs**: run ID, UTC collection timestamp, search term, MLU site.
- **observations**: per run and item ID, seller, title, category, price, currency, sold count, listing creation/status, raw response, sold count quality.

### Critical semantic distinctions

- Listing ID != unique product != SKU != category.
- Seller count != seller supply volume.
- Listing creation date != first sale date.
- Accumulated sales (if exposed) != periodic sales.
- Positive difference between comparable counters != audited paid orders.
- Search result sampling != random sampling or category census.
- A missing price/counter must never be coerced to 0.
- A numeric sold count is tagged `numeric_unverified` until source-access and semantics checks pass.
- Mixed currencies and pack sizes must be segmented before price averages or share estimates.

### Known technical debt for M1

- Respect published API quota and Terms; add request budget/backoff auditing.
- Evaluate OAuth refresh-token handling via secure secret storage; never commit credentials.
- Persist failed HTTP calls and field missingness, not only console warnings.
- Confirm exact access to listings search and detail for this application.
- Introduce pagination and stable sampling strategy.
- Define item-to-product canonicalization (packs/variants).
- Introduce versioned schemas and migration tooling before larger datasets.
- Cross-date inference only for same listing, same counter semantics and known timestamps.
- Report currency-specific price distributions (current simple CLI mean is informational only).
- Validate licensing and data-use/commercialization rights before any resale of information.

## Security

No credentials in repository, fixtures, logs or SQLite metadata. Store `.env` locally, out of version control. Use least-privilege OAuth scopes. CI must run offline against fixtures only.
