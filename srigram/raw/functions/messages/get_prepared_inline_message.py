#  Srigram - Telegram MTProto API Framework for Python
#  Copyright (C) 2026 Srigram
#
#  This product is a fork and includes software originally developed by Dan Tès (Pyrogram).
#  Copyright (C) 2017-2024 Dan <https://github.com/delivrance>
#
#  This product also includes modifications by Pyrofork Contributors.

from io import BytesIO

from srigram.raw.core.primitives import Int, Long, Int128, Int256, Bool, Bytes, String, Double, Vector
from srigram.raw.core import TLObject
from srigram import raw
from typing import List, Optional, Any

# # # # # # # # # # # # # # # # # # # # # # # #
#               !!! WARNING !!!               #
#          This is a generated file!          #
# All changes made in this file will be lost! #
# # # # # # # # # # # # # # # # # # # # # # # #


class GetPreparedInlineMessage(TLObject):  # type: ignore
    """Telegram API function.

    Details:
        - Layer: ``222``
        - ID: ``857EBDB8``

    Parameters:
        bot (:obj:`InputUser <srigram.raw.base.InputUser>`):
            N/A

        id (``str``):
            N/A

    Returns:
        :obj:`messages.PreparedInlineMessage <srigram.raw.base.messages.PreparedInlineMessage>`
    """

    __slots__: List[str] = ["bot", "id"]

    ID = 0x857ebdb8
    QUALNAME = "functions.messages.GetPreparedInlineMessage"

    def __init__(self, *, bot: "raw.base.InputUser", id: str) -> None:
        self.bot = bot  # InputUser
        self.id = id  # string

    @staticmethod
    def read(b: BytesIO, *args: Any) -> "GetPreparedInlineMessage":
        # No flags
        
        bot = TLObject.read(b)
        
        id = String.read(b)
        
        return GetPreparedInlineMessage(bot=bot, id=id)

    def write(self, *args) -> bytes:
        b = BytesIO()
        b.write(Int(self.ID, False))

        # No flags
        
        b.write(self.bot.write())
        
        b.write(String(self.id))
        
        return b.getvalue()
