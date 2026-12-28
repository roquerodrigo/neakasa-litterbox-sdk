"""Public API surface for the Neakasa SDK."""

from __future__ import annotations

from .client import NeakasaClient
from .exceptions import (
    ApiError,
    AuthenticationError,
    GatewayTimeoutError,
    InvalidCredentialsError,
    NeakasaError,
    SessionExpiredError,
    TransportError,
)
from .models import (
    Cat,
    CatGender,
    CleaningMode,
    DailyStatistics,
    Device,
    DeviceRole,
    DeviceStatus,
    LoginResult,
    OperatingState,
    RecordType,
    Region,
    StatusUpdate,
    ToiletRecord,
    UserInfo,
)
from .reconnect_policy import DEFAULT_RECONNECT_POLICY, ReconnectPolicy
from .status_stream import StatusStream

__all__ = [
    "DEFAULT_RECONNECT_POLICY",
    "ApiError",
    "AuthenticationError",
    "Cat",
    "CatGender",
    "CleaningMode",
    "DailyStatistics",
    "Device",
    "DeviceRole",
    "DeviceStatus",
    "GatewayTimeoutError",
    "InvalidCredentialsError",
    "LoginResult",
    "NeakasaClient",
    "NeakasaError",
    "OperatingState",
    "ReconnectPolicy",
    "RecordType",
    "Region",
    "SessionExpiredError",
    "StatusStream",
    "StatusUpdate",
    "ToiletRecord",
    "TransportError",
    "UserInfo",
]
