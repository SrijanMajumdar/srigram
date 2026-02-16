import asyncio
import logging
import pytest
from unittest.mock import MagicMock, patch
from srigram.client import Client
import httpx

# Configure logging
logging.basicConfig(level=logging.INFO)

@pytest.mark.asyncio
async def test_send_message():
    bot_token = "123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11"
    chat_id = 123456789
    text = "Hello, world!"

    # Mock response
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {"ok": True, "result": {"message_id": 1}}
    mock_response.raise_for_status.return_value = None

    # We need to mock the client instance that is returned by httpx.AsyncClient()
    # and also returned by __aenter__

    mock_client_instance = MagicMock()

    # Mock the post method to be awaitable
    future = asyncio.Future()
    future.set_result(mock_response)
    mock_client_instance.post.return_value = future

    # Make the mock client instance an async context manager
    # When 'async with httpx.AsyncClient() as client:' executes:
    # 1. httpx.AsyncClient() is called, returning an instance.
    # 2. instance.__aenter__() is called, returning the client object to be bound to 'client'.

    # So we patch httpx.AsyncClient class.
    with patch("httpx.AsyncClient") as MockAsyncClient:
        # The return value of calling the class (constructor) is the instance
        mock_instance = MockAsyncClient.return_value

        # When entering context, return the same instance (or a specific mock)
        # We need __aenter__ to be awaitable if it's an async context manager?
        # No, __aenter__ returns an awaitable, or is async def.
        # But MagicMock's __aenter__ is not async by default.

        # Let's set __aenter__ return value to be an awaitable that returns mock_client_instance
        # Actually, if we use MagicMock, we can just set return_value.

        async def async_aenter(*args, **kwargs):
            return mock_client_instance

        async def async_aexit(*args, **kwargs):
            pass

        mock_instance.__aenter__ = async_aenter
        mock_instance.__aexit__ = async_aexit

        client = Client(bot_token)
        result = await client.send_message(chat_id, text)

        print("Result:", result)
        assert result == {"ok": True, "result": {"message_id": 1}}

        # Verify the call
        expected_url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
        expected_payload = {"chat_id": chat_id, "text": text}

        mock_client_instance.post.assert_called_once_with(expected_url, json=expected_payload)
        print("Verification successful!")

if __name__ == "__main__":
    asyncio.run(test_send_message())
