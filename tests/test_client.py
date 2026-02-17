import pytest
import asyncio
import os
from unittest.mock import MagicMock, patch, AsyncMock
from srigram import SriClient
from srigram.types import Message, Chat, User, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery

@pytest.fixture
def client():
    return SriClient("token", signature="Sri")

@pytest.mark.asyncio
async def test_request_json(client):
    # Mock the return value of post
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {"ok": True, "result": {}}
    mock_response.raise_for_status.return_value = None

    # Mock the client instance methods
    mock_client_instance = MagicMock()
    mock_client_instance.post.return_value = asyncio.Future()
    mock_client_instance.post.return_value.set_result(mock_response)

    # Replace the internal client with the mock
    client._client = mock_client_instance

    response = await client.sri_request("testMethod", data={"key": "value"})
    assert response == {"ok": True, "result": {}}
    mock_client_instance.post.assert_called_with(
        "https://api.telegram.org/bottoken/testMethod",
        json={"key": "value"},
        timeout=10.0
    )

@pytest.mark.asyncio
async def test_send_message(client):
    client.sri_request = AsyncMock(return_value={"ok": True, "result": {"message_id": 1}})

    markup = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="btn")]])
    await client.sri_send_message(123, "text", reply_markup=markup)

    client.sri_request.assert_called_with(
        "sendMessage",
        data={"chat_id": 123, "text": "text", "reply_markup": markup.to_dict()}
    )

@pytest.mark.asyncio
async def test_dispatcher(client):
    # Mock _sri_request to handle getMe and then pass through
    get_me_response = {"ok": True, "result": {"id": 1, "first_name": "Test", "username": "test_bot"}}

    # Mock get_updates to return one update then raise CancelledError to stop loop
    update_data = {
        "update_id": 1,
        "message": {
            "message_id": 1,
            "date": 123456,
            "chat": {"id": 123, "type": "private"},
            "from": {"id": 456, "is_bot": False, "first_name": "Test"},
            "text": "/start"
        }
    }

    # Mock _sri_request to return getMe first
    client._sri_request = AsyncMock(return_value=get_me_response)

    # We use side_effect to return list first time, then raise CancelledError
    client.sri_get_updates = AsyncMock(side_effect=[{"ok": True, "result": [update_data]}, asyncio.CancelledError])

    handler_called = asyncio.Future()

    @client.sri_on_message()
    async def handler(c, m):
        assert isinstance(m, Message)
        assert m.text == "/start"
        assert m.chat.id == 123
        assert m.sri == client
        handler_called.set_result(True)

    try:
        await client.sri_run()
    except asyncio.CancelledError:
        pass

    await asyncio.sleep(0.1)
    assert handler_called.done()
    assert handler_called.result()

@pytest.mark.asyncio
async def test_bound_method(client):
    msg = Message(
        message_id=1, date=123,
        chat=Chat(id=123, type="private"),
        sri=client
    )

    client.sri_send_message = AsyncMock(return_value={"ok": True})
    await msg.sri_reply_text("reply")

    client.sri_send_message.assert_called_with(chat_id=123, text="reply", reply_markup=None)
