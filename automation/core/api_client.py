"""统一封装 HTTP 请求的基础 API 客户端。"""

from __future__ import annotations

from collections.abc import Mapping
from time import perf_counter
from types import TracebackType
from typing import Any, Self

import allure

"""
第三方库 httpx。
使用的对象
- httpx.Client
- httpx.Response
- httpx.Timeout
- httpx.BaseTransport
- httpx.HTTPError
功能
- 同步 HTTP 请求。
- 连接池。
- 超时。
- SSL 校验。
- base_url。
- 请求头合并。
- JSON 序列化。
- 网络异常。
- MockTransport 测试。
"""
import httpx

from .allure_utils import attach_redacted_json

"""
APITransportError: 没有获得正常 HTTP 响应:连接拒绝,DNS失败,超时,代理错误, 保存： method,url,cause
CircuitOpenError: 熔断器在 HTTP 发送前阻止请求， 保存: method, url, retry_after_seconds
ReadOnlyViolationError: 只读策略在 HTTP 发送前阻止写请求, 保存: method, url
"""
from .exceptions import (
    APITransportError,
    CircuitOpenError,
    ReadOnlyViolationError,
)

"""
get_logger: 按 automation.* 命名空间返回 logger。
format_log_data: 执行 redact_data → json.dumps 用于生成安全、可读的日志和附件内容。
"""
from .logger import format_log_data, get_logger

"""
record_request_exchange: 按当前测试保存: request, response
内部使用 ContextVar, _REQUEST_HISTORY: ContextVar[list[dict[str, Any]] | None] 
这样多个测试之间请求历史不会互相污染,每次记录前会调 redact_data()
"""
from .request_context import record_request_exchange

"""
RequestRateLimiter: 限制同一客户端相邻请求的最小间隔
CircuitBreaker: 通过 closed/open/half_open 三态阻止故障期间的请求风暴
"""

from .request_guard import CircuitBreaker, RequestRateLimiter

"""
trace_context:
返回当前测试的:
TraceContext(
    trace_id="...",
    traffic_tag="automation.dev",
)
内部用 ContextVar 按测试隔离。
"""

from .trace_context import get_trace_context

"""
这是模块级 logger,用于:
- 请求日志。
- 响应日志。
- 只读阻止。
- 熔断阻止。
- 传输异常。
"""
logger = get_logger(
    __name__
)  # __name__ 在当前模块运行时通常是 core.api_client， get_logger会转成 automation.core.api_client

DEFAULT_BASE_URL = "http://127.0.0.1:8000"  # 正式测试通常由 Settings 和 fixture 显式传入，不依赖该默认值
DEFAULT_TIMEOUT_SECONDS = 10.0  # 默认 HTTP 超时 10 秒

"""
frozenset
Python 内置类型。

特点：
- 无序集合。
- 不可修改。
- 成员检查速度快。
"""
READ_ONLY_METHODS = frozenset(
    {
        "GET",
        "HEAD",
        "OPTIONS",
    }
)


class APIClient:
    """为测试框架提供统一配置和请求日志的 HTTP 客户端。"""

    def __init__(
        self,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float | httpx.Timeout = DEFAULT_TIMEOUT_SECONDS,
        default_headers: Mapping[str, str] | None = None,
        verify_ssl: bool = True,
        read_only: bool = True,
        min_request_interval_seconds: float = 0.0,
        circuit_failure_threshold: int = 3,
        circuit_recovery_seconds: float = 30.0,
        transport: httpx.BaseTransport | None = None,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.verify_ssl = verify_ssl
        self.read_only = read_only

        headers = {"Accept": "application/json"}
        if default_headers:
            headers.update(default_headers)

        self._client = httpx.Client(
            base_url=self.base_url,
            timeout=timeout,
            headers=headers,
            verify=verify_ssl,
            transport=transport,
        )  # httpx.Client 内部管理连接池，适合 session 级复用
        self.rate_limiter = RequestRateLimiter(
            min_request_interval_seconds,
        )  # 构造限流器
        self.circuit_breaker = CircuitBreaker(
            circuit_failure_threshold,
            circuit_recovery_seconds,
        )  # 构造熔断器

    def request(
        self,
        method: str,
        path: str,
        *,
        params: Mapping[str, Any] | None = None,
        json_body: Any | None = None,
        headers: Mapping[str, str] | None = None,
    ) -> httpx.Response:  # httpx.Response: 保留状态码, 保留 headers, 保留 request, 保留 text/content, 允许调用方 .json()
        """发送请求并记录脱敏后的完整请求响应上下文。"""
        normalized_path = f"/{path.lstrip('/')}"
        method = method.upper()
        request_url = f"{self.base_url}{normalized_path}"

        if self.read_only and method not in READ_ONLY_METHODS:  # 只读检查
            logger.warning(
                "只读模式阻止写请求: %s %s",
                method,
                request_url,
            )
            raise ReadOnlyViolationError(
                method=method,
                url=request_url,
            )
        try:
            self.circuit_breaker.before_request(  # 熔断检查
                method=method,
                url=request_url,
            )
        except CircuitOpenError as exc:
            logger.warning("请求被熔断器阻止: %s", exc)
            raise

        self.rate_limiter.wait()  # 限流等待

        started_at = perf_counter()

        trace = get_trace_context()  # trace注入
        request_headers = dict(headers) if headers is not None else {}

        if trace is not None:
            request_headers.update(trace.headers)

        effective_headers = dict(self._client.headers)
        effective_headers.update(request_headers)

        request_context = {
            "method": method,
            "url": request_url,
            "params": params,
            "headers": effective_headers,
            "body": json_body,
            "trace_id": trace.trace_id if trace is not None else None,
            "traffic_tag": trace.traffic_tag if trace is not None else None,
        }
        # logger.info(
        #     "API request details:\n%s",
        #     format_log_data(request_context),
        # )

        request_options: dict[str, Any] = {}
        if params is not None:
            request_options["params"] = params
        if json_body is not None:
            request_options["json"] = json_body
        if request_headers:
            request_options["headers"] = request_headers

        with allure.step(f"HTTP {method} {normalized_path}"):
            logger.info(
                "API request details:\n%s",
                format_log_data(request_context),
            )
            attach_redacted_json(
                name="请求上下文",
                data=request_context,
            )

            try:
                response = self._client.request(
                    method,
                    normalized_path,
                    **request_options,
                )
                self.circuit_breaker.record_success()
            except httpx.HTTPError as exc:
                self.circuit_breaker.record_failure()

                logger.exception(
                    "API request failed %s %s",
                    method,
                    request_url,
                )
                record_request_exchange(
                    request_context,
                    {
                        "transport_error": {
                            "type": type(exc).__name__,
                            "message": str(exc),
                        }
                    },
                )
                raise APITransportError(
                    method=method,
                    url=request_url,
                    cause=exc,
                ) from exc

            elapsed_ms = (perf_counter() - started_at) * 1000
            logger.info(
                "API response %s %s -> %s (%.2f ms)",
                method,
                response.request.url,
                response.status_code,
                elapsed_ms,
            )

            response_context = {
                "status_code": response.status_code,
                "headers": dict(response.headers),
                "body": self._read_response_body(response),
                "elapsed_ms": round(elapsed_ms, 2),
            }
            logger.info(
                "API response details:\n%s",
                format_log_data(response_context),
            )
            attach_redacted_json(
                name="响应上下文",
                data=response_context,
            )
            record_request_exchange(
                request_context,
                response_context,
            )

        return response

    def get(
        self,
        path: str,
        *,
        params: Mapping[str, Any] | None = None,
        headers: Mapping[str, str] | None = None,
    ) -> httpx.Response:
        return self.request("GET", path, params=params, headers=headers)

    def post(
        self,
        path: str,
        *,
        json_body: Any | None = None,
        params: Mapping[str, Any] | None = None,
        headers: Mapping[str, str] | None = None,
    ) -> httpx.Response:
        return self.request(
            "POST",
            path,
            params=params,
            json_body=json_body,
            headers=headers,
        )

    def put(
        self,
        path: str,
        *,
        json_body: Any | None = None,
        params: Mapping[str, Any] | None = None,
        headers: Mapping[str, str] | None = None,
    ) -> httpx.Response:
        return self.request(
            "PUT",
            path,
            params=params,
            json_body=json_body,
            headers=headers,
        )

    def delete(
        self,
        path: str,
        *,
        params: Mapping[str, Any] | None = None,
        headers: Mapping[str, str] | None = None,
    ) -> httpx.Response:
        return self.request("DELETE", path, params=params, headers=headers)

    def close(self) -> None:
        """关闭底层连接池。"""
        self._client.close()

    # 符合被上下文管理器使用时需要实现的两个方法
    def __enter__(self) -> Self:
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        self.close()

    @staticmethod
    def _read_response_body(response: httpx.Response) -> Any:
        """优先读取 JSON，非 JSON 响应则返回文本。"""
        try:
            return response.json()
        except ValueError:
            return response.text
