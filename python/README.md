# crawlora-costco — Costco API client for Python

Python client for Crawlora's hosted Costco API. It exposes 6 API endpoints covering product search, category discovery, product details, delivery estimates, reviews, and warehouse locations. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=costco-python-homepage); the package does not run a browser or scrape
Costco locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Costco or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=costco-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=costco-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=costco-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=costco-python-pricing)

## Install

```sh
python -m pip install crawlora-costco
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=costco-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=costco-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_costco import CostcoClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with CostcoClient(api_key=api_key) as client:
    result_1 = client.search(query='olive oil')
    print(result_1)
    result_2 = client.product(id='100368230')
    print(result_2)
```

The package also exports `Client` as an alias for `CostcoClient`. Operation
methods are available directly in snake_case and through the `costco`
group. The async package client is `AsyncCostcoClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-costco/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-costco/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_costco import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search(query='olive oil')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-costco/blob/main/examples/python.py) for a complete usage example.

## Supported Costco API endpoints

This package exposes every route below through direct snake_case methods and the `costco` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-costco/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/costco/categories` | `costco-categories` | Get Costco category facets |
| `GET` | `/costco/product/{id}` | `costco-product` | Get a Costco product's detail |
| `GET` | `/costco/product/{id}/availability` | `costco-product-availability` | Get a Costco product's delivery estimate |
| `GET` | `/costco/product/{id}/reviews` | `costco-product-reviews` | Get a Costco product's reviews |
| `GET` | `/costco/search` | `costco-search` | Search Costco products |
| `GET` | `/costco/warehouses` | `costco-warehouses` | Find nearby Costco warehouses |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
