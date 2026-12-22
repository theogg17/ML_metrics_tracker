# Verified docs and unresolved evidence (as of 2026-12-22)

Official references:
- [Mercado Libre — Items & Searches](https://developers.mercadolibre.com.uy/en_us/visits-resource/items-and-searches): `/sites/{site_id}/search` is a public-resource search with authorized API usage.
- [Mercado Libre — List Products](https://developers.mercadolibre.com.uy/en_us/tools/list-products): `/items/{item_id}` includes fields such as price, sold_quantity and date_created in documented examples; actual access is context-dependent.
- [Mercado Libre — Trends](https://developers.mercadolibre.com.uy/en_us/items-and-searches/trends): weekly country/category trends, bearer token required; **not quantities sold**.
- [Mercado Libre — Authentication](https://developers.mercadolibre.com.uy/es_ar/autenticacion-y-autorizacion): application OAuth authorization and token refresh.
- [Mercado Libre — Items & Searches (quantity caveats)](https://developers.mercadolibre.com.uy/en_us/tools/items-and-searches): publicly available quantity figures can be referential/bucketed.

**Documentation is evidence of endpoint contracts, not evidence that this specific app can access competitors' exact counters.**

## Field-access audit to perform with authorized app

| Field / endpoint | Expected | Validated with real MLU account? |
| --- | --- | --- |
| MLU search | listing search results | No |
| MLU item detail | listed metadata | No |
| sold_quantity | possible counter; permissions/semantics uncertain | No |
| date_created | listing creation if available | No |
| MLU trends | weekly demand-interest signal | No |
| stock | may be referential/bucketed | No |
| visits of another seller | likely restricted/private | No |
| exact buyer orders | not public | No |

## Risk register

- **Access risk (high):** restricted endpoint, application authorization and token expiration.
- **Measurement risk (high):** missing/bucketed counters, returns, republishing, counter resets.
- **Selection risk (high):** search ranking biases which offers enter the sample.
- **Matching risk (high):** 1, 5 and 10 bag bundles are not interchangeable.
- **Profit risk (high):** duties, fees and product compliance unknown until sourced.
- **Temporal risk (medium):** daily snapshots do not recover pre-collection history.
- **Vendor dependency (high):** future endpoint policy/access changes.

No official or paid service should be described as producing true units/day without validating provenance and counter semantics.
