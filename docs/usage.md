# Costco API endpoint reference and client usage

This reference lists all 6 public Costco API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/costco`, `crawlora-costco`, and `crawlora-costco` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Costco locally; Crawlora is independent from and not endorsed by Costco or its owners.

The package tracks the public API contract revision `sha256:d886d2285769842d9bfc9326f4d135804a0803febc3d14cd1f0b90cbbf2beaa7` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `costco`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `categories` | `categories` | `costco.categories` | `GET /costco/categories` | `query` (query, optional) | Get Costco category facets |
| `product` | `product` | `costco.product` | `GET /costco/product/{id}` | `id` (path, required) | Get a Costco product's detail |
| `productAvailability` | `product_availability` | `costco.product_availability` | `GET /costco/product/{id}/availability` | `id` (path, required), `postal_code` (query, required), `state` (query, required) | Get a Costco product's delivery estimate |
| `productReviews` | `product_reviews` | `costco.product_reviews` | `GET /costco/product/{id}/reviews` | `id` (path, required) | Get a Costco product's reviews |
| `search` | `search` | `costco.search` | `GET /costco/search` | `query` (query, optional), `category` (query, optional) | Search Costco products |
| `warehouses` | `warehouses` | `costco.warehouses` | `GET /costco/warehouses` | `latitude` (query, required), `longitude` (query, required) | Find nearby Costco warehouses |

## Client forms

- JavaScript: import `CostcoClient` (also exported as `Client`) from `@crawlora-org/costco`; use `new CostcoClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `CostcoClient` (also exported as `Client`) from `crawlora_costco`; use `with CostcoClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncCostcoClient`, used with `async with` and `await`.
- Rust: add `crawlora-costco` with Cargo; import `Client` and the generated operation parameter struct, then call `client.costco.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-costco/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
