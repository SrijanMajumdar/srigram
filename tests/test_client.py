import pytest
import asyncio
import os
from unittest.mock import MagicMock, patch, AsyncMock
from srigram.client import Client
from srigram.types import Message, Chat, User, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery

@pytest.fixture
def client():
    return Client("token")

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

    # Mock the context manager
    async def async_enter(*args, **kwargs):
        return mock_client_instance
    async def async_exit(*args, **kwargs):
        pass

    mock_client_instance.__aenter__ = async_enter
    mock_client_instance.__aexit__ = async_exit

    with patch("httpx.AsyncClient", return_value=mock_client_instance):
        response = await client.request("testMethod", data={"key": "value"})
        assert response == {"ok": True, "result": {}}
        mock_client_instance.post.assert_called_with(
            "https://api.telegram.org/bottoken/testMethod",
            json={"key": "value"}
        )

@pytest.mark.asyncio
async def test_send_message(client):
    client.request = AsyncMock(return_value={"ok": True, "result": {"message_id": 1}})

    markup = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="btn")]])
    await client.send_message(123, "text", reply_markup=markup)

    client.request.assert_called_with(
        "sendMessage",
        data={"chat_id": 123, "text": "text", "reply_markup": markup.to_dict()}
    )

@pytest.mark.asyncio
async def test_dispatcher(client):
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

    # We use side_effect to return list first time, then raise CancelledError
    client.get_updates = AsyncMock(side_effect=[[update_data], asyncio.CancelledError])

    handler_called = asyncio.Future()

    @client.on_message
    async def handler(c, m):
        assert isinstance(m, Message)
        assert m.text == "/start"
        assert m.chat.id == 123
        assert m._client == client
        handler_called.set_result(True)

    try:
        await client.run()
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
        _client=client
    )

    client.send_message = AsyncMock(return_value={"ok": True})
    await msg.reply_text("reply")

    client.send_message.assert_called_with(chat_id=123, text="reply", reply_markup=None)

@pytest.mark.asyncio
async def test_send_photo_url(client):
    client.request = AsyncMock(return_value={"ok": True})
    await client.send_photo(123, "http://example.com/photo.jpg")

    client.request.assert_called_with(
        "sendPhoto",
        data={"chat_id": 123, "photo": "http://example.com/photo.jpg", "caption": None, "reply_markup": None},
        files=None
    )

@pytest.mark.asyncio
async def test_send_photo_file(client, tmp_path):
    # Create a dummy file
    d = tmp_path / "test_img.jpg"
    d.write_bytes(b"content")
    file_path = str(d)

    client.request = AsyncMock(return_value={"ok": True})

    # We need to ensure that open() works. It will be called inside _send_media.
    # But since we are running in real environment (tmp_path), we can let it open the real file.

    await client.send_photo(123, file_path, caption="caption")

    # Verify call
    args, kwargs = client.request.call_args
    assert args[0] == "sendPhoto"
    assert kwargs['data'] == {"chat_id": 123, "caption": "caption", "reply_markup": None}
    assert "photo" in kwargs['files']
    # File should be closed after call, so reading from it might fail or return nothing if closed.
    # But checking if it was passed is enough.
    assert kwargs['files']['photo'].name == file_path
