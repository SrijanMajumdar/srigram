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


class InputInvoiceBusinessBotTransferStars(TLObject):  # type: ignore
    """Telegram API type.

    Constructor of :obj:`~srigram.raw.base.InputInvoice`.

    Details:
        - Layer: ``222``
        - ID: ``F4997E42``

    Parameters:
        bot (:obj:`InputUser <srigram.raw.base.InputUser>`):
            N/A

        stars (``int`` ``64-bit``):
            N/A

    """

    __slots__: List[str] = ["bot", "stars"]

    ID = 0xf4997e42
    QUALNAME = "types.InputInvoiceBusinessBotTransferStars"

    def __init__(self, *, bot: "raw.base.InputUser", stars: int) -> None:
        self.bot = bot  # InputUser
        self.stars = stars  # long

    @staticmethod
    def read(b: BytesIO, *args: Any) -> "InputInvoiceBusinessBotTransferStars":
        # No flags
        
        bot = TLObject.read(b)
        
        stars = Long.read(b)
        
        return InputInvoiceBusinessBotTransferStars(bot=bot, stars=stars)

    def write(self, *args) -> bytes:
        b = BytesIO()
        b.write(Int(self.ID, False))

        # No flags
        
        b.write(self.bot.write())
        
        b.write(Long(self.stars))
        
        return b.getvalue()
