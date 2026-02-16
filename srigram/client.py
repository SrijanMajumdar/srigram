import asyncio
import logging
import httpx
import os
import json
from typing import Optional, Callable, Dict, Any, Union, List
from .types import Message, CallbackQuery, InlineKeyboardMarkup

class Client:
    def __init__(self, bot_token: str):
        self.bot_token = bot_token
        self.base_url = f"https://api.telegram.org/bot{self.bot_token}"
        self.message_handlers = []
        self.callback_query_handlers = []
        self._running = False

    async def request(self, method: str, data: Optional[Dict[str, Any]] = None, files: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None) -> Dict[str, Any]:
        url = f"{self.base_url}/{method}"
        req_timeout = timeout if timeout is not None else 10.0

        async with httpx.AsyncClient(timeout=req_timeout) as client:
            try:
                if files:
                    # When sending files, use multipart/form-data.
                    # Complex objects in 'data' (like reply_markup) must be JSON-serialized strings.
                    form_data = {}
                    if data:
                        for k, v in data.items():
                            if isinstance(v, (dict, list)):
                                form_data[k] = json.dumps(v)
                            else:
                                form_data[k] = str(v)

                    response = await client.post(url, data=form_data, files=files)
                else:
                    # Send as JSON
                    response = await client.post(url, json=data)

                response.raise_for_status()
                return response.json()
            except httpx.HTTPStatusError as e:
                logging.error(f"HTTP error {e.response.status_code}: {e.response.text}")
                raise
            except httpx.RequestError as e:
                logging.error(f"Request error: {e}")
                raise

    def on_message(self, func: Callable):
        self.message_handlers.append(func)
        return func

    def on_callback_query(self, func: Callable):
        self.callback_query_handlers.append(func)
        return func

    async def get_updates(self, offset: Optional[int] = None, timeout: int = 30) -> list:
        data = {"timeout": timeout}
        if offset:
            data["offset"] = offset
        # Set httpx timeout slightly larger than the polling timeout
        result = await self.request("getUpdates", data=data, timeout=timeout + 10.0)
        return result.get("result", [])

    async def run(self):
        self._running = True
        offset = 0
        logging.info("Bot started polling...")
        while self._running:
            try:
                updates = await self.get_updates(offset=offset)
                for update in updates:
                    offset = update["update_id"] + 1

                    if "message" in update:
                        message = Message.from_dict(update["message"], client=self)
                        for handler in self.message_handlers:
                            asyncio.create_task(handler(self, message))

                    elif "callback_query" in update:
                        callback_query = CallbackQuery.from_dict(update["callback_query"], client=self)
                        for handler in self.callback_query_handlers:
                            asyncio.create_task(handler(self, callback_query))

            except Exception as e:
                logging.error(f"Error in polling loop: {e}")
                await asyncio.sleep(5)

    # API Methods
    async def send_message(self, chat_id: Union[int, str], text: str, reply_markup: Optional[InlineKeyboardMarkup] = None):
        data = {"chat_id": chat_id, "text": text}
        if reply_markup:
            data["reply_markup"] = reply_markup.to_dict()
        return await self.request("sendMessage", data=data)

    async def edit_message_text(self, chat_id: Union[int, str], message_id: int, text: str, reply_markup: Optional[InlineKeyboardMarkup] = None):
        data = {"chat_id": chat_id, "message_id": message_id, "text": text}
        if reply_markup:
            data["reply_markup"] = reply_markup.to_dict()
        return await self.request("editMessageText", data=data)

    async def delete_message(self, chat_id: Union[int, str], message_id: int):
        data = {"chat_id": chat_id, "message_id": message_id}
        return await self.request("deleteMessage", data=data)

    async def forward_message(self, chat_id: Union[int, str], from_chat_id: Union[int, str], message_id: int):
        data = {"chat_id": chat_id, "from_chat_id": from_chat_id, "message_id": message_id}
        return await self.request("forwardMessage", data=data)

    async def copy_message(self, chat_id: Union[int, str], from_chat_id: Union[int, str], message_id: int, caption: Optional[str] = None, reply_markup: Optional[InlineKeyboardMarkup] = None):
        data = {"chat_id": chat_id, "from_chat_id": from_chat_id, "message_id": message_id}
        if caption:
            data["caption"] = caption
        if reply_markup:
            data["reply_markup"] = reply_markup.to_dict()
        return await self.request("copyMessage", data=data)

    async def answer_callback_query(self, callback_query_id: str, text: Optional[str] = None, show_alert: bool = False):
        data = {"callback_query_id": callback_query_id, "show_alert": show_alert}
        if text:
            data["text"] = text
        return await self.request("answerCallbackQuery", data=data)

    # Media Methods Helper
    async def _send_media(self, method: str, chat_id: Union[int, str], media_key: str, media: Union[str, Any], **kwargs):
        data = {"chat_id": chat_id}
        data.update(kwargs)

        # Handle reply_markup if present in kwargs
        if "reply_markup" in data and data["reply_markup"]:
             data["reply_markup"] = data["reply_markup"].to_dict()

        file_to_close = None
        files = None

        try:
            if isinstance(media, str):
                if os.path.exists(media) and os.path.isfile(media):
                    file_to_close = open(media, "rb")
                    files = {media_key: file_to_close}
                else:
                    data[media_key] = media
            else:
                # Assume file-like object or binary
                files = {media_key: media}

            return await self.request(method, data=data, files=files)
        finally:
            if file_to_close:
                file_to_close.close()

    async def send_photo(self, chat_id: Union[int, str], photo: Union[str, Any], caption: Optional[str] = None, reply_markup: Optional[InlineKeyboardMarkup] = None):
        return await self._send_media("sendPhoto", chat_id, "photo", photo, caption=caption, reply_markup=reply_markup)

    async def send_animation(self, chat_id: Union[int, str], animation: Union[str, Any], caption: Optional[str] = None, reply_markup: Optional[InlineKeyboardMarkup] = None):
        return await self._send_media("sendAnimation", chat_id, "animation", animation, caption=caption, reply_markup=reply_markup)

    async def send_document(self, chat_id: Union[int, str], document: Union[str, Any], caption: Optional[str] = None, reply_markup: Optional[InlineKeyboardMarkup] = None):
        return await self._send_media("sendDocument", chat_id, "document", document, caption=caption, reply_markup=reply_markup)

    async def send_video(self, chat_id: Union[int, str], video: Union[str, Any], caption: Optional[str] = None, reply_markup: Optional[InlineKeyboardMarkup] = None):
        return await self._send_media("sendVideo", chat_id, "video", video, caption=caption, reply_markup=reply_markup)
