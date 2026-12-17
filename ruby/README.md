# Crawlora Costco API client for Ruby (`crawlora-costco`)

This Ruby gem calls Crawlora's hosted Costco API at `https://api.crawlora.net/api/v1`. It exposes 6 endpoints covering product search, category discovery, product details, delivery estimates, reviews, and warehouse locations; it does not call or scrape Costco directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=costco-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=costco-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=costco-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=costco-ruby-pricing)

## Install

```ruby
gem "crawlora-costco"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=costco-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=costco-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/costco"

client = Crawlora::Costco::Client.new
result = client.request("costco-search", JSON.parse("{\"query\": \"olive oil\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 6 API operations.

```ruby
client = Crawlora::Costco::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Costco API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-costco/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/costco/categories` | `costco-categories` | Get Costco category facets |
| `GET` | `/costco/product/{id}` | `costco-product` | Get a Costco product's detail |
| `GET` | `/costco/product/{id}/availability` | `costco-product-availability` | Get a Costco product's delivery estimate |
| `GET` | `/costco/product/{id}/reviews` | `costco-product-reviews` | Get a Costco product's reviews |
| `GET` | `/costco/search` | `costco-search` | Search Costco products |
| `GET` | `/costco/warehouses` | `costco-warehouses` | Find nearby Costco warehouses |

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=costco-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=costco-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-costco) for account setup, the API operation reference, and release history.
