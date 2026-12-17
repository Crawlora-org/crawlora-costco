import os

from crawlora_costco import CostcoClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with CostcoClient(api_key=api_key) as client:
    search = client.search(query='olive oil')
    print('search', search)
    product = client.product(id='100368230')
    print('product', product)
