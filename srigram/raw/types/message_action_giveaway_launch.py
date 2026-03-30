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


class MessageActionGiveawayLaunch(TLObject):  # type: ignore
    """Telegram API type.

    Constructor of :obj:`~srigram.raw.base.MessageAction`.

    Details:
        - Layer: ``222``
        - ID: ``A80F51E4``

    Parameters:
        stars (``int`` ``64-bit``, *optional*):
            N/A

    """

    __slots__: List[str] = ["stars"]

    ID = 0xa80f51e4
    QUALNAME = "types.MessageActionGiveawayLaunch"

    def __init__(self, *, stars: Optional[int] = None) -> None:
        self.stars = stars  # flags.0?long

    @staticmethod
    def read(b: BytesIO, *args: Any) -> "MessageActionGiveawayLaunch":
        
        flags = Int.read(b)
        
        stars = Long.read(b) if flags & (1 << 0) else None
        return MessageActionGiveawayLaunch(stars=stars)

    def write(self, *args) -> bytes:
        b = BytesIO()
        b.write(Int(self.ID, False))

        flags = 0
        flags |= (1 << 0) if self.stars is not None else 0
        b.write(Int(flags))
        
        if self.stars is not None:
            b.write(Long(self.stars))
        
        return b.getvalue()
