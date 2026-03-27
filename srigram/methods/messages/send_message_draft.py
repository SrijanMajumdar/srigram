#  Pyrofork - Telegram MTProto API Client Library for Python
#  Copyright (C) 2017-present Dan <https://github.com/delivrance>
#  Copyright (C) 2022-present Mayuri-Chan <https://github.com/Mayuri-Chan>
#
#  This file is part of Pyrofork.
#
#  Pyrofork is free software: you can redistribute it and/or modify
#  it under the terms of the GNU Lesser General Public License as published
#  by the Free Software Foundation, either version 3 of the License, or
#  (at your option) any later version.
#
#  Pyrofork is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#  GNU Lesser General Public License for more details.
#
#  You should have received a copy of the GNU Lesser General Public License
#  along with Pyrofork.  If not, see <http://www.gnu.org/licenses/>.

from typing import AsyncGenerator, Union

import srigram
from srigram import raw, utils
from srigram import types


class SendMessageDraft:
    async def send_message_draft(
        self: "srigram.Client",
        chat_id: Union[int, str],
        text_stream: AsyncGenerator[str, None],
        **kwargs
    ) -> "types.Message":
        """Stream generated text chunks to user's screen using Telegram native draft action.

        Args:
            chat_id: Target chat identifier.
            text_stream: An asynchronous generator that yields chunks of text.
            **kwargs: Extra arguments to pass to the final send_message call (e.g., `reply_to_message_id`, `parse_mode`, etc.).

        Returns:
            The final Sent message object.
        """

        rnd_id = self.rnd_id()
        chunked_text = ""

        peer = await self.resolve_peer(chat_id)
        top_msg_id = kwargs.get("message_thread_id") or kwargs.get("reply_to_message_id")

        async for chunk in text_stream:
            chunked_text += chunk

            # parse entities for the current chunk
            parse_mode = kwargs.get("parse_mode")
            entities = kwargs.get("entities")
            message, parsed_entities = (await utils.parse_text_entities(self, chunked_text, parse_mode, entities)).values()

            action = raw.types.SendMessageTextDraftAction(
                random_id=rnd_id,
                text=raw.types.TextWithEntities(
                    text=message,
                    entities=parsed_entities or []
                )
            )

            await self.invoke(
                raw.functions.messages.SetTyping(
                    peer=peer,
                    action=action,
                    top_msg_id=top_msg_id
                )
            )

        return await self.send_message(chat_id=chat_id, text=chunked_text, **kwargs)
