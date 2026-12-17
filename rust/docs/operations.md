# Crawlora Costco Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `6`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| costco | `costco.categories` | `costco-categories` | `GET /costco/categories` | `query` (query String) | `ApiKeyAuth` | `CostcoCategoriesResponse` |  |
| costco | `costco.product` | `costco-product` | `GET /costco/product/{id}` | `id` (path String required) | `ApiKeyAuth` | `CostcoProductResponse` |  |
| costco | `costco.product_availability` | `costco-product-availability` | `GET /costco/product/{id}/availability` | `id` (path String required)<br>`postal_code` (query String required)<br>`state` (query String required) | `ApiKeyAuth` | `CostcoProductAvailabilityResponse` |  |
| costco | `costco.product_reviews` | `costco-product-reviews` | `GET /costco/product/{id}/reviews` | `id` (path String required) | `ApiKeyAuth` | `CostcoProductReviewsResponse` |  |
| costco | `costco.search` | `costco-search` | `GET /costco/search` | `query` (query String)<br>`category` (query String) | `ApiKeyAuth` | `CostcoSearchResponse` |  |
| costco | `costco.warehouses` | `costco-warehouses` | `GET /costco/warehouses` | `latitude` (query f64 required)<br>`longitude` (query f64 required) | `ApiKeyAuth` | `CostcoWarehousesResponse` |  |
