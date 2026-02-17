import pytest
from unittest.mock import MagicMock, AsyncMock
from srigram.types import CallbackQuery, User, Message
from srigram.client.sri_client import SriClient

@pytest.fixture
def client():
    c = SriClient("token", signature="Sri")
    c._sri_request = AsyncMock()
    return c

@pytest.mark.asyncio
async def test_callback_query(client):
    data = {
        "id": "1",
        "from": {"id": 123, "is_bot": False, "first_name": "User"},
        "message": {
            "message_id": 1,
            "date": 123456,
            "chat": {"id": 123, "type": "private"},
            "text": "test"
        },
        "chat_instance": "instance",
        "data": "cb_data"
    }

    cq = CallbackQuery.from_dict(data, client)
    assert cq.id == "1"
    assert cq.data == "cb_data"
    assert cq.from_user.id == 123
    assert cq.sri == client

    await cq.sri_answer("ok", show_alert=True)
    client._sri_request.assert_called_with(
        "answerCallbackQuery",
        {"callback_query_id": "1", "text": "ok", "show_alert": True}
    )
