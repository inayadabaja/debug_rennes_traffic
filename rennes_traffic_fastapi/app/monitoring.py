from __future__ import annotations

from collections import deque
from dataclasses import dataclass, field
from statistics import mean
from time import perf_counter
from typing import Any, Deque, Dict

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

from .config import settings


@dataclass
class MonitoringState:
    total_requests: int = 0
    total_errors: int = 0
    consecutive_failures: int = 0
    response_times: Deque[float] = field(default_factory=lambda: deque(maxlen=200))
    endpoint_calls: Dict[str, int] = field(default_factory=dict)
    endpoint_errors: Dict[str, int] = field(default_factory=dict)
    prediction_count: int = 0
    data_refresh_success: int = 0
    data_refresh_failures: int = 0

    def record_request(self, path: str, duration: float, is_error: bool) -> None:
        self.total_requests += 1
        self.response_times.append(duration)
        self.endpoint_calls[path] = self.endpoint_calls.get(path, 0) + 1
        if is_error:
            self.total_errors += 1
            self.consecutive_failures += 1
            self.endpoint_errors[path] = self.endpoint_errors.get(path, 0) + 1
        else:
            self.consecutive_failures = 0

    @property
    def error_rate(self) -> float:
        if self.total_requests == 0:
            return 0.0
        return self.total_errors / self.total_requests

    @property
    def avg_response_time(self) -> float:
        if not self.response_times:
            return 0.0
        return mean(self.response_times)

    def alert_flags(self) -> dict[str, bool]:
        return {
            "high_error_rate": self.error_rate > settings.alert_error_rate_threshold,
            "slow_responses": self.avg_response_time > settings.alert_response_time_seconds,
            "consecutive_failures": self.consecutive_failures >= settings.alert_consecutive_failures,
        }

    def summary(self) -> dict[str, Any]:
        return {
            "total_requests": self.total_requests,
            "total_errors": self.total_errors,
            "error_rate": round(self.error_rate, 4),
            "average_response_time_seconds": round(self.avg_response_time, 4),
            "consecutive_failures": self.consecutive_failures,
            "prediction_count": self.prediction_count,
            "data_refresh_success": self.data_refresh_success,
            "data_refresh_failures": self.data_refresh_failures,
            "endpoint_calls": self.endpoint_calls,
            "endpoint_errors": self.endpoint_errors,
            "alerts": self.alert_flags(),
        }


monitoring_state = MonitoringState()


class MetricsMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):  # type: ignore[override]
        start = perf_counter()
        is_error = False
        try:
            response = await call_next(request)
            if response.status_code >= 500:
                is_error = True
            return response
        except Exception:
            is_error = True
            raise
        finally:
            duration = perf_counter() - start
            monitoring_state.record_request(request.url.path, duration, is_error)
