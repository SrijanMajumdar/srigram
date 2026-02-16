from typing import Union, Optional, Any
from ...types import InlineKeyboardMarkup

class SriEditMessage:
    async def sri_edit_message(
        self,
        chat_id: Union[int, str],
        message_id: int,
        text: str,
        reply_markup: Optional[InlineKeyboardMarkup] = None
    ):
        data = {"chat_id": chat_id, "message_id": message_id, "text": text}
        if reply_markup:
            data["reply_markup"] = reply_markup.to_dict()
        return await self.sri_request("editMessageText", data=data)
