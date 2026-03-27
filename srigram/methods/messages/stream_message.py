import asyncio
from typing import AsyncGenerator, Union, Optional

import srigram
from srigram import types

class StreamMessage:
    async def stream_message(
        self: "srigram.Client",
        chat_id: Union[int, str],
        text_stream: AsyncGenerator[str, None],
        interval: float = 0.5,
        **kwargs
    ) -> "types.Message":
        """Send message by streaming text chunks.

        .. include:: /_includes/usable-by/users-bots.rst

        Parameters:
            chat_id (``int`` | ``str``):
                Unique identifier (int) or username (str) of the target chat.
                For your personal cloud (Saved Messages) you can simply use "me" or "self".
                For a contact that exists in your Telegram address book you can use his phone number (str).
                You can also use chat public link in form of *t.me/<username>* (str).

            text_stream (AsyncGenerator[str, None]):
                An asynchronous generator that yields chunks of strings to be sent as a message.

            interval (``float``, *optional*):
                The interval in seconds between message updates. Defaults to 0.5.

            **kwargs:
                Additional arguments to pass to the underlying :meth:`~srigram.Client.send_message` and :meth:`~srigram.Client.edit_message_text` methods.

        Returns:
            :obj:`~srigram.types.Message`: On success, the sent message object is returned.
        """
        message: Optional[types.Message] = None
        accumulated_text = ""

        async for chunk in text_stream:
            accumulated_text += chunk

            if not message:
                message = await self.send_message(chat_id=chat_id, text=accumulated_text, **kwargs)
            else:
                await asyncio.sleep(interval)
                message = await self.edit_message_text(
                    chat_id=chat_id,
                    message_id=message.id,
                    text=accumulated_text,
                    **kwargs
                )

        return message
