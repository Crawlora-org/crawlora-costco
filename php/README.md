# Crawlora Costco API client for PHP (`crawlora/costco`)

This PHP package calls Crawlora's hosted Costco API at `https://api.crawlora.net/api/v1`. It exposes 6 endpoints covering product search, category discovery, product details, delivery estimates, reviews, and warehouse locations. It does not call or scrape Costco directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=costco-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=costco-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=costco-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=costco-php-pricing)

## Install

```sh
composer require crawlora/costco
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=costco-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=costco-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Costco\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("costco-search", ['query' => 'olive oil']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 6 API operations.

## Supported Costco API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-costco/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/costco/categories` | `costco-categories` | Get Costco category facets |
| `GET` | `/costco/product/{id}` | `costco-product` | Get a Costco product's detail |
| `GET` | `/costco/product/{id}/availability` | `costco-product-availability` | Get a Costco product's delivery estimate |
| `GET` | `/costco/product/{id}/reviews` | `costco-product-reviews` | Get a Costco product's reviews |
| `GET` | `/costco/search` | `costco-search` | Search Costco products |
| `GET` | `/costco/warehouses` | `costco-warehouses` | Find nearby Costco warehouses |

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=costco-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=costco-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-costco). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-costco/blob/main/docs/usage.md).
