from typing import Union, Optional, Any
from ...types import InlineKeyboardMarkup

class SriSendMessage:
    async def sri_send_message(
        self,
        chat_id: Union[int, str],
        text: str,
        reply_markup: Optional[InlineKeyboardMarkup] = None
    ):
        data = {"chat_id": chat_id, "text": text}
        if reply_markup:
            data["reply_markup"] = reply_markup.to_dict()
        return await self.sri_request("sendMessage", data=data)
