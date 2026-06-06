from __future__ import annotations

from typing import TYPE_CHECKING

from google.protobuf.empty_pb2 import Empty

from bingo.gen.api.v1.functions_connect import FunctionServiceClientSync
from bingo.gen.api.v1.functions_pb2 import (
    GetFunctionCallRequest,
    GetFunctionCallResponse,
    SetFunctionCallReturnValueRequest,
)

if TYPE_CHECKING:
    from bingo.client import ClientConfig


class FunctionsResource:
    def __init__(self, config: ClientConfig) -> None:
        self._config = config
        self._client = FunctionServiceClientSync(config.api_url, timeout_ms=config.timeout_ms)

    def get_call(self, id: str) -> GetFunctionCallResponse:
        return self._client.get_function_call(
            GetFunctionCallRequest(id=id),
            headers=self._config.headers,
            timeout_ms=self._config.timeout_ms,
        )

    def set_return_value(self, id: str, return_value: str) -> Empty:
        return self._client.set_function_call_return_value(
            SetFunctionCallReturnValueRequest(id=id, returnValue=return_value),
            headers=self._config.headers,
            timeout_ms=self._config.timeout_ms,
        )
