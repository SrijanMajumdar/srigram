import pytest
from unittest.mock import MagicMock, AsyncMock
from srigram.client.sri_client import SriClient
from srigram.types import Message, Chat

@pytest.fixture
def client():
    c = SriClient("token", signature="Sri")
    c._sri_request = AsyncMock()
    return c

@pytest.mark.asyncio
async def test_chat_methods(client):
    chat = Chat(id=123, type="group", sri=client)

    await chat.sri_ban_member(456)
    client._sri_request.assert_called_with("banChatMember", {"chat_id": 123, "user_id": 456})

    await chat.sri_unban_member(456)
    client._sri_request.assert_called_with("unbanChatMember", {"chat_id": 123, "user_id": 456})

    await chat.sri_get_member_count()
    client._sri_request.assert_called_with("getChatMemberCount", {"chat_id": 123})

@pytest.mark.asyncio
async def test_message_methods(client):
    msg = Message(
        message_id=1, date=123,
        chat=Chat(id=123, type="group", sri=client),
        sri=client
    )

    await msg.sri_ban_member(456)
    client._sri_request.assert_called_with("banChatMember", {"chat_id": 123, "user_id": 456})

    from srigram.types.keyboards.inline_keyboard import InlineKeyboardMarkup, InlineKeyboardButton
    mk = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="btn", callback_data="cb")]])

    # Mock sri_send_message because sri_reply_text calls it
    client.sri_send_message = AsyncMock()

    await msg.sri_reply_text("reply", reply_markup=mk)

    # Check if reply_markup was serialized
    import json
    expected_rm = json.dumps(mk.to_dict())
    client.sri_send_message.assert_called_with(
        chat_id=123,
        text="reply",
        reply_markup=expected_rm
    )
