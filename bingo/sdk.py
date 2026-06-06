from __future__ import annotations

import os
from typing import Any

from google.protobuf.json_format import MessageToDict

from bingo.client import Client
from bingo.gen.api.v1.functions_pb2 import GetFunctionCallResponse


def get_function_call(call_id: str | None = None, *, client: Client | None = None) -> GetFunctionCallResponse:
    if call_id is None:
        call_id = os.environ["CALL_ID"]
    if client is None:
        client = Client()
    return client.functions.get_call(call_id)


def get_fn_call_args(call_id: str | None = None, *, client: Client | None = None) -> dict[str, Any]:
    response = get_function_call(call_id, client=client)
    return {
        name: MessageToDict(arg.value, preserving_proto_field_name=True).get("value")
        for name, arg in response.args.items()
    }


def respond_to_function(call_id: str | None, return_value: str, *, client: Client | None = None) -> None:
    if call_id is None:
        call_id = os.environ["CALL_ID"]
    if client is None:
        client = Client()
    client.functions.set_return_value(call_id, return_value)
