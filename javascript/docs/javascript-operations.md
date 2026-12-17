# Crawlora Costco JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `6`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| costco | `costco.categories` | `costco-categories` | `GET /costco/categories` | `query` (query string) | `ApiKeyAuth` | `CostcoCategoriesResponse` |  |
| costco | `costco.product` | `costco-product` | `GET /costco/product/{id}` | `id` (path string required) | `ApiKeyAuth` | `CostcoProductResponse` |  |
| costco | `costco.productAvailability` | `costco-product-availability` | `GET /costco/product/{id}/availability` | `id` (path string required)<br>`postal_code` (query string required)<br>`state` (query string required) | `ApiKeyAuth` | `CostcoProductAvailabilityResponse` |  |
| costco | `costco.productReviews` | `costco-product-reviews` | `GET /costco/product/{id}/reviews` | `id` (path string required) | `ApiKeyAuth` | `CostcoProductReviewsResponse` |  |
| costco | `costco.search` | `costco-search` | `GET /costco/search` | `query` (query string)<br>`category` (query string) | `ApiKeyAuth` | `CostcoSearchResponse` |  |
| costco | `costco.warehouses` | `costco-warehouses` | `GET /costco/warehouses` | `latitude` (query number required)<br>`longitude` (query number required) | `ApiKeyAuth` | `CostcoWarehousesResponse` |  |
