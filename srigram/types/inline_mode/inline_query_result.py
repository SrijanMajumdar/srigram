#  Srigram - Telegram MTProto API Client Library for Python
#  Copyright (C) 2017-present Dan <https://github.com/delivrance>
#  Copyright (C) 2026-present SrijanMajumdar <https://github.com/SrijanMajumdar>
#
#  This file is part of Srigram.
#
#  Srigram is free software: you can redistribute it and/or modify
#  it under the terms of the GNU Lesser General Public License as published
#  by the Free Software Foundation, either version 3 of the License, or
#  (at your option) any later version.
#
#  Srigram is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#  GNU Lesser General Public License for more details.
#
#  You should have received a copy of the GNU Lesser General Public License
#  along with Srigram.  If not, see <http://www.gnu.org/licenses/>.

from uuid import uuid4

import srigram
from srigram import types
from ..object import Object


class InlineQueryResult(Object):
    """One result of an inline query.

    - :obj:`~srigram.types.InlineQueryResultCachedAudio`
    - :obj:`~srigram.types.InlineQueryResultCachedDocument`
    - :obj:`~srigram.types.InlineQueryResultCachedAnimation`
    - :obj:`~srigram.types.InlineQueryResultCachedPhoto`
    - :obj:`~srigram.types.InlineQueryResultCachedSticker`
    - :obj:`~srigram.types.InlineQueryResultCachedVideo`
    - :obj:`~srigram.types.InlineQueryResultCachedVoice`
    - :obj:`~srigram.types.InlineQueryResultArticle`
    - :obj:`~srigram.types.InlineQueryResultAudio`
    - :obj:`~srigram.types.InlineQueryResultContact`
    - :obj:`~srigram.types.InlineQueryResultDocument`
    - :obj:`~srigram.types.InlineQueryResultAnimation`
    - :obj:`~srigram.types.InlineQueryResultLocation`
    - :obj:`~srigram.types.InlineQueryResultPhoto`
    - :obj:`~srigram.types.InlineQueryResultVenue`
    - :obj:`~srigram.types.InlineQueryResultVideo`
    - :obj:`~srigram.types.InlineQueryResultVoice`
    """

    def __init__(
        self,
        type: str,
        id: str,
        input_message_content: "types.InputMessageContent",
        reply_markup: "types.InlineKeyboardMarkup"
    ):
        super().__init__()

        self.type = type
        self.id = str(uuid4()) if id is None else str(id)
        self.input_message_content = input_message_content
        self.reply_markup = reply_markup

    async def write(self, client: "srigram.Client"):
        pass
