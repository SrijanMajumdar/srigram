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


class MessageActionSuggestedPostSuccess(TLObject):  # type: ignore
    """Telegram API type.

    Constructor of :obj:`~srigram.raw.base.MessageAction`.

    Details:
        - Layer: ``222``
        - ID: ``95DDCF69``

    Parameters:
        price (:obj:`StarsAmount <srigram.raw.base.StarsAmount>`):
            N/A

    """

    __slots__: List[str] = ["price"]

    ID = 0x95ddcf69
    QUALNAME = "types.MessageActionSuggestedPostSuccess"

    def __init__(self, *, price: "raw.base.StarsAmount") -> None:
        self.price = price  # StarsAmount

    @staticmethod
    def read(b: BytesIO, *args: Any) -> "MessageActionSuggestedPostSuccess":
        # No flags
        
        price = TLObject.read(b)
        
        return MessageActionSuggestedPostSuccess(price=price)

    def write(self, *args) -> bytes:
        b = BytesIO()
        b.write(Int(self.ID, False))

        # No flags
        
        b.write(self.price.write())
        
        return b.getvalue()
