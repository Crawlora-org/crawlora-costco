from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelCostcoWarehousesResponseDoc = TypedDict('ModelCostcoWarehousesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCostcoWarehousesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCostcoWarehousesResponse = TypedDict('ModelCostcoWarehousesResponse', {
    'extras': NotRequired[dict[str, Any]],
    'warehouses': NotRequired[list[ModelCostcoWarehouse]],
}, total=False)

ModelCostcoWarehouse = TypedDict('ModelCostcoWarehouse', {
    'address_line1': NotRequired[str],
    'city': NotRequired[str],
    'distance_miles': NotRequired[float],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'name': NotRequired[str],
    'postal_code': NotRequired[str],
    'state': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelCostcoSearchResponseDoc = TypedDict('ModelCostcoSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCostcoSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCostcoSearchResponse = TypedDict('ModelCostcoSearchResponse', {
    'category': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'is_partial': NotRequired[bool],
    'products': NotRequired[list[ModelCostcoProductSummary]],
    'query': NotRequired[str],
    'source': NotRequired[Literal['product_sitemap']],
    'total_count': NotRequired[int],
}, total=False)

ModelCostcoProductSummary = TypedDict('ModelCostcoProductSummary', {
    'brand': NotRequired[str],
    'categories': NotRequired[list[str]],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'model': NotRequired[str],
    'rating': NotRequired[float],
    'rating_count': NotRequired[int],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelCostcoProductReviewsResponseDoc = TypedDict('ModelCostcoProductReviewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCostcoProductReviewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCostcoProductReviewsResponse = TypedDict('ModelCostcoProductReviewsResponse', {
    'average_rating': NotRequired[float],
    'extras': NotRequired[dict[str, Any]],
    'product_id': NotRequired[str],
    'reviews': NotRequired[list[ModelCostcoReview]],
    'total_count': NotRequired[int],
}, total=False)

ModelCostcoReview = TypedDict('ModelCostcoReview', {
    'author': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'rating': NotRequired[int],
    'recommended': NotRequired[bool],
    'submitted_at': NotRequired[str],
    'text': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelCostcoProductAvailabilityResponseDoc = TypedDict('ModelCostcoProductAvailabilityResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCostcoProductAvailability],
    'msg': NotRequired[str],
}, total=False)

ModelCostcoProductAvailability = TypedDict('ModelCostcoProductAvailability', {
    'availability': NotRequired[str],
    'available_for_sale': NotRequired[bool],
    'estimated_delivery_date': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'fulfilled_by': NotRequired[str],
    'product_id': NotRequired[str],
    'supplier_available_date': NotRequired[str],
}, total=False)

ModelCostcoProductResponseDoc = TypedDict('ModelCostcoProductResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCostcoProduct],
    'msg': NotRequired[str],
}, total=False)

ModelCostcoProduct = TypedDict('ModelCostcoProduct', {
    'buyable': NotRequired[bool],
    'description': NotRequired[str],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'list_price': NotRequired[float],
    'manufacturer': NotRequired[str],
    'membership_required': NotRequired[bool],
    'price': NotRequired[float],
    'rating': NotRequired[float],
    'rating_count': NotRequired[int],
    'title': NotRequired[str],
}, total=False)

ModelCostcoCategoriesResponseDoc = TypedDict('ModelCostcoCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCostcoCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCostcoCategoriesResponse = TypedDict('ModelCostcoCategoriesResponse', {
    'categories': NotRequired[list[ModelCostcoCategory]],
    'extras': NotRequired[dict[str, Any]],
    'query': NotRequired[str],
}, total=False)

ModelCostcoCategory = TypedDict('ModelCostcoCategory', {
    'count': NotRequired[int],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

CostcoCategoriesResponse = ModelCostcoCategoriesResponseDoc
CostcoCategoriesParams = TypedDict('CostcoCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': NotRequired[str],
}, total=False)

CostcoProductResponse = ModelCostcoProductResponseDoc
CostcoProductParams = TypedDict('CostcoProductParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

CostcoProductAvailabilityResponse = ModelCostcoProductAvailabilityResponseDoc
CostcoProductAvailabilityParams = TypedDict('CostcoProductAvailabilityParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'postal_code': Required[str],
    'state': Required[str],
}, total=False)

CostcoProductReviewsResponse = ModelCostcoProductReviewsResponseDoc
CostcoProductReviewsParams = TypedDict('CostcoProductReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

CostcoSearchResponse = ModelCostcoSearchResponseDoc
CostcoSearchParams = TypedDict('CostcoSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': NotRequired[str],
    'category': NotRequired[str],
}, total=False)

CostcoWarehousesResponse = ModelCostcoWarehousesResponseDoc
CostcoWarehousesParams = TypedDict('CostcoWarehousesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'latitude': Required[float],
    'longitude': Required[float],
}, total=False)

class CostcoGroup:
    @overload
    def categories(self, **params: Unpack[CostcoCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[CostcoCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[CostcoCategoriesDefaultParams]) -> CostcoCategoriesResponse: ...
    @overload
    def product(self, **params: Unpack[CostcoProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[CostcoProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[CostcoProductDefaultParams]) -> CostcoProductResponse: ...
    @overload
    def product_availability(self, **params: Unpack[CostcoProductAvailabilityStreamParams]) -> BinaryIO: ...
    @overload
    def product_availability(self, **params: Unpack[CostcoProductAvailabilityTextResponseParams]) -> str: ...
    @overload
    def product_availability(self, **params: Unpack[CostcoProductAvailabilityDefaultParams]) -> CostcoProductAvailabilityResponse: ...
    @overload
    def product_reviews(self, **params: Unpack[CostcoProductReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def product_reviews(self, **params: Unpack[CostcoProductReviewsTextResponseParams]) -> str: ...
    @overload
    def product_reviews(self, **params: Unpack[CostcoProductReviewsDefaultParams]) -> CostcoProductReviewsResponse: ...
    @overload
    def search(self, **params: Unpack[CostcoSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[CostcoSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[CostcoSearchDefaultParams]) -> CostcoSearchResponse: ...
    @overload
    def warehouses(self, **params: Unpack[CostcoWarehousesStreamParams]) -> BinaryIO: ...
    @overload
    def warehouses(self, **params: Unpack[CostcoWarehousesTextResponseParams]) -> str: ...
    @overload
    def warehouses(self, **params: Unpack[CostcoWarehousesDefaultParams]) -> CostcoWarehousesResponse: ...

OperationId = Literal[
    'costco-categories',
    'costco-product',
    'costco-product-availability',
    'costco-product-reviews',
    'costco-search',
    'costco-warehouses',
]

class CrawloraClient:
    costco: CostcoGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['costco-categories'],
        params: CostcoCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CostcoCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['costco-product'],
        params: CostcoProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CostcoProductResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['costco-product-availability'],
        params: CostcoProductAvailabilityParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CostcoProductAvailabilityResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['costco-product-reviews'],
        params: CostcoProductReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CostcoProductReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['costco-search'],
        params: CostcoSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CostcoSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['costco-warehouses'],
        params: CostcoWarehousesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CostcoWarehousesResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['costco-categories'],
        params: CostcoCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CostcoCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['costco-product'],
        params: CostcoProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CostcoProductResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['costco-product-availability'],
        params: CostcoProductAvailabilityParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CostcoProductAvailabilityResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['costco-product-reviews'],
        params: CostcoProductReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CostcoProductReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['costco-search'],
        params: CostcoSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CostcoSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['costco-warehouses'],
        params: CostcoWarehousesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CostcoWarehousesResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class CostcoClient(CrawloraClient):
    def __enter__(self) -> CostcoClient: ...
    @overload
    def categories(self, **params: Unpack[CostcoCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[CostcoCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[CostcoCategoriesDefaultParams]) -> CostcoCategoriesResponse: ...
    @overload
    def product(self, **params: Unpack[CostcoProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[CostcoProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[CostcoProductDefaultParams]) -> CostcoProductResponse: ...
    @overload
    def product_availability(self, **params: Unpack[CostcoProductAvailabilityStreamParams]) -> BinaryIO: ...
    @overload
    def product_availability(self, **params: Unpack[CostcoProductAvailabilityTextResponseParams]) -> str: ...
    @overload
    def product_availability(self, **params: Unpack[CostcoProductAvailabilityDefaultParams]) -> CostcoProductAvailabilityResponse: ...
    @overload
    def product_reviews(self, **params: Unpack[CostcoProductReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def product_reviews(self, **params: Unpack[CostcoProductReviewsTextResponseParams]) -> str: ...
    @overload
    def product_reviews(self, **params: Unpack[CostcoProductReviewsDefaultParams]) -> CostcoProductReviewsResponse: ...
    @overload
    def search(self, **params: Unpack[CostcoSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[CostcoSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[CostcoSearchDefaultParams]) -> CostcoSearchResponse: ...
    @overload
    def warehouses(self, **params: Unpack[CostcoWarehousesStreamParams]) -> BinaryIO: ...
    @overload
    def warehouses(self, **params: Unpack[CostcoWarehousesTextResponseParams]) -> str: ...
    @overload
    def warehouses(self, **params: Unpack[CostcoWarehousesDefaultParams]) -> CostcoWarehousesResponse: ...

class AsyncCostcoClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncCostcoClient: ...
    costco: _AsyncCostcoGroup
    @overload
    async def categories(self, **params: Unpack[CostcoCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[CostcoCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[CostcoCategoriesDefaultParams]) -> CostcoCategoriesResponse: ...
    @overload
    async def product(self, **params: Unpack[CostcoProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[CostcoProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[CostcoProductDefaultParams]) -> CostcoProductResponse: ...
    @overload
    async def product_availability(self, **params: Unpack[CostcoProductAvailabilityStreamParams]) -> BinaryIO: ...
    @overload
    async def product_availability(self, **params: Unpack[CostcoProductAvailabilityTextResponseParams]) -> str: ...
    @overload
    async def product_availability(self, **params: Unpack[CostcoProductAvailabilityDefaultParams]) -> CostcoProductAvailabilityResponse: ...
    @overload
    async def product_reviews(self, **params: Unpack[CostcoProductReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def product_reviews(self, **params: Unpack[CostcoProductReviewsTextResponseParams]) -> str: ...
    @overload
    async def product_reviews(self, **params: Unpack[CostcoProductReviewsDefaultParams]) -> CostcoProductReviewsResponse: ...
    @overload
    async def search(self, **params: Unpack[CostcoSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[CostcoSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[CostcoSearchDefaultParams]) -> CostcoSearchResponse: ...
    @overload
    async def warehouses(self, **params: Unpack[CostcoWarehousesStreamParams]) -> BinaryIO: ...
    @overload
    async def warehouses(self, **params: Unpack[CostcoWarehousesTextResponseParams]) -> str: ...
    @overload
    async def warehouses(self, **params: Unpack[CostcoWarehousesDefaultParams]) -> CostcoWarehousesResponse: ...

class _AsyncCostcoGroup:
    @overload
    async def categories(self, **params: Unpack[CostcoCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[CostcoCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[CostcoCategoriesDefaultParams]) -> CostcoCategoriesResponse: ...
    @overload
    async def product(self, **params: Unpack[CostcoProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[CostcoProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[CostcoProductDefaultParams]) -> CostcoProductResponse: ...
    @overload
    async def product_availability(self, **params: Unpack[CostcoProductAvailabilityStreamParams]) -> BinaryIO: ...
    @overload
    async def product_availability(self, **params: Unpack[CostcoProductAvailabilityTextResponseParams]) -> str: ...
    @overload
    async def product_availability(self, **params: Unpack[CostcoProductAvailabilityDefaultParams]) -> CostcoProductAvailabilityResponse: ...
    @overload
    async def product_reviews(self, **params: Unpack[CostcoProductReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def product_reviews(self, **params: Unpack[CostcoProductReviewsTextResponseParams]) -> str: ...
    @overload
    async def product_reviews(self, **params: Unpack[CostcoProductReviewsDefaultParams]) -> CostcoProductReviewsResponse: ...
    @overload
    async def search(self, **params: Unpack[CostcoSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[CostcoSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[CostcoSearchDefaultParams]) -> CostcoSearchResponse: ...
    @overload
    async def warehouses(self, **params: Unpack[CostcoWarehousesStreamParams]) -> BinaryIO: ...
    @overload
    async def warehouses(self, **params: Unpack[CostcoWarehousesTextResponseParams]) -> str: ...
    @overload
    async def warehouses(self, **params: Unpack[CostcoWarehousesDefaultParams]) -> CostcoWarehousesResponse: ...

CostcoCategoriesDefaultParams = TypedDict('CostcoCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': NotRequired[str],
}, total=False)

CostcoCategoriesTextResponseParams = TypedDict('CostcoCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': NotRequired[str],
}, total=False)

CostcoCategoriesStreamParams = TypedDict('CostcoCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': NotRequired[str],
}, total=False)

CostcoProductDefaultParams = TypedDict('CostcoProductDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

CostcoProductTextResponseParams = TypedDict('CostcoProductTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

CostcoProductStreamParams = TypedDict('CostcoProductStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

CostcoProductAvailabilityDefaultParams = TypedDict('CostcoProductAvailabilityDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'postal_code': Required[str],
    'state': Required[str],
}, total=False)

CostcoProductAvailabilityTextResponseParams = TypedDict('CostcoProductAvailabilityTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'postal_code': Required[str],
    'state': Required[str],
}, total=False)

CostcoProductAvailabilityStreamParams = TypedDict('CostcoProductAvailabilityStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'postal_code': Required[str],
    'state': Required[str],
}, total=False)

CostcoProductReviewsDefaultParams = TypedDict('CostcoProductReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

CostcoProductReviewsTextResponseParams = TypedDict('CostcoProductReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

CostcoProductReviewsStreamParams = TypedDict('CostcoProductReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

CostcoSearchDefaultParams = TypedDict('CostcoSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': NotRequired[str],
    'category': NotRequired[str],
}, total=False)

CostcoSearchTextResponseParams = TypedDict('CostcoSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': NotRequired[str],
    'category': NotRequired[str],
}, total=False)

CostcoSearchStreamParams = TypedDict('CostcoSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': NotRequired[str],
    'category': NotRequired[str],
}, total=False)

CostcoWarehousesDefaultParams = TypedDict('CostcoWarehousesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'latitude': Required[float],
    'longitude': Required[float],
}, total=False)

CostcoWarehousesTextResponseParams = TypedDict('CostcoWarehousesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'latitude': Required[float],
    'longitude': Required[float],
}, total=False)

CostcoWarehousesStreamParams = TypedDict('CostcoWarehousesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'latitude': Required[float],
    'longitude': Required[float],
}, total=False)
