import asyncio
import httpx
import logging
import json
from typing import Optional, Dict, Any, Union
from ..methods import Methods
from .dispatcher import Dispatcher
from ..handlers import SriMessageHandler, SriCallbackHandler
from ..errors import SriSignatureError

class SriClient(Methods):
    def __init__(self, bot_token: str, *, signature: str = None):
        if signature != "Sri":
            raise SriSignatureError("Invalid signature. You must provide signature='Sri'")

        self.bot_token = bot_token
        self.base_url = f"https://api.telegram.org/bot{self.bot_token}"
        self.dispatcher = Dispatcher(self)
        self._running = False
        self._client = httpx.AsyncClient(timeout=10.0)

    async def _sri_request(self, method: str, payload: dict, **kwargs) -> Dict[str, Any]:
        url = f"{self.base_url}/{method}"
        try:
            response = await self._client.post(url, json=payload, **kwargs)
            response.raise_for_status()
            return response.json()
        except httpx.HTTPStatusError as e:
            logging.error(f"HTTP error {e.response.status_code}: {e.response.text}")
            raise
        except httpx.RequestError as e:
            logging.error(f"Request error: {e}")
            raise

    async def sri_request(self, method: str, data: Optional[Dict[str, Any]] = None, files: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None) -> Dict[str, Any]:
        req_timeout = timeout if timeout is not None else 10.0

        if not files:
            return await self._sri_request(method, data or {}, timeout=req_timeout)

        url = f"{self.base_url}/{method}"

        try:
            form_data = {}
            if data:
                for k, v in data.items():
                    if isinstance(v, (dict, list)):
                        form_data[k] = json.dumps(v)
                    else:
                        form_data[k] = str(v)
            response = await self._client.post(url, data=form_data, files=files, timeout=req_timeout)

            response.raise_for_status()
            return response.json()
        except httpx.HTTPStatusError as e:
            logging.error(f"HTTP error {e.response.status_code}: {e.response.text}")
            raise
        except httpx.RequestError as e:
            logging.error(f"Request error: {e}")
            raise

    def sri_on_message(self, filters=None):
        def decorator(func):
            self.dispatcher.message_handlers.append(SriMessageHandler(func, filters))
            return func
        return decorator

    def sri_on_callback_query(self, filters=None):
        def decorator(func):
            self.dispatcher.callback_query_handlers.append(SriCallbackHandler(func, filters))
            return func
        return decorator

    async def sri_get_updates(self, offset: int, timeout: int = 60):
        payload = {"offset": offset, "timeout": timeout}
        return await self._sri_request("getUpdates", payload, timeout=timeout + 10.0)

    async def close(self):
        await self._client.aclose()

    async def sri_run(self):
        offset = 0
        logging.info("SriClient started polling...")

        try:
            me = await self._sri_request("getMe", {})
            result = me["result"]
            print(f"========================================")
            print(f"  Srigram Bot: {result['first_name']} (@{result['username']})")
            print(f"  ID: {result['id']}")
            print(f"========================================")
            print("Thanks for using Srigram. For any kind of support, contact t.me/Srijanmajumdar")
        except Exception as e:
            logging.error(f"Failed to get bot info: {e}")
            # Continue polling anyway or raise? Usually fine to continue or log.
            # But the requirement implies strict printing.
            # I'll let it pass if it fails to not block startup completely, but log it.

        try:
            while True:
                try:
                    response = await self.sri_get_updates(offset)
                    if "result" in response and response["result"]:
                        for update in response["result"]:
                            print(f"New Update: {update}")
                            offset = update["update_id"] + 1
                            await self.dispatcher.process_update(update)
                    await asyncio.sleep(0.1)
                except Exception as e:
                    print(e)
                    await asyncio.sleep(1)
        finally:
            await self.close()
