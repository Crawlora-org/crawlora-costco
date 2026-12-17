# Costco clients for Crawlora

Official Crawlora client packages for the hosted Costco API. Access 6 API endpoints covering product search, category discovery, product details, delivery estimates, reviews, and warehouse locations from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Costco locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Costco or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=costco-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=costco-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=costco-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=costco-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/costco`](javascript/README.md)
- Python: [`crawlora-costco`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-costco`](go.mod)
- Ruby: [`crawlora-costco`](ruby/README.md)
- Java: [`net.crawlora:crawlora-costco:0.1.0`](java/README.md)
- PHP: [`crawlora/costco`](php/README.md)
- Rust: [`crawlora-costco`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=costco-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=costco-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=costco-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 6 selected public Costco API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/costco/categories` | `costco-categories` | Get Costco category facets |
| `GET` | `/costco/product/{id}` | `costco-product` | Get a Costco product's detail |
| `GET` | `/costco/product/{id}/availability` | `costco-product-availability` | Get a Costco product's delivery estimate |
| `GET` | `/costco/product/{id}/reviews` | `costco-product-reviews` | Get a Costco product's reviews |
| `GET` | `/costco/search` | `costco-search` | Search Costco products |
| `GET` | `/costco/warehouses` | `costco-warehouses` | Find nearby Costco warehouses |

## License

MIT. See [LICENSE](LICENSE).
