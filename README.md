# bingo

Python client for the Bingo function-call API.

## Install

```bash
uv add https://<your-bingo-host>/python/bingo-0.1.0-py3-none-any.whl
```

## Usage in VM functions

VM commands receive `CALL_ID`. The SDK reads auth from `BINGO_API_TOKEN` and the backend URL from `BINGO_BASE_URL` automatically.

```python
import os
import bingo

call_id = os.environ["CALL_ID"]
args = bingo.get_fn_call_args(call_id)

# do work...

bingo.respond_to_function(call_id, "done")
```

Low-level client usage:

```python
from bingo import Client

client = Client()  # uses BINGO_BASE_URL/BINGO_API_TOKEN by default
call = client.functions.get_call("<call-id>")
client.functions.set_return_value("<call-id>", "done")
```
