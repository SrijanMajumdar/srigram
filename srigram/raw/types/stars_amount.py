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


class StarsAmount(TLObject):  # type: ignore
    """Telegram API type.

    Constructor of :obj:`~srigram.raw.base.StarsAmount`.

    Details:
        - Layer: ``222``
        - ID: ``BBB6B4A3``

    Parameters:
        amount (``int`` ``64-bit``):
            N/A

        nanos (``int`` ``32-bit``):
            N/A

    """

    __slots__: List[str] = ["amount", "nanos"]

    ID = 0xbbb6b4a3
    QUALNAME = "types.StarsAmount"

    def __init__(self, *, amount: int, nanos: int) -> None:
        self.amount = amount  # long
        self.nanos = nanos  # int

    @staticmethod
    def read(b: BytesIO, *args: Any) -> "StarsAmount":
        # No flags
        
        amount = Long.read(b)
        
        nanos = Int.read(b)
        
        return StarsAmount(amount=amount, nanos=nanos)

    def write(self, *args) -> bytes:
        b = BytesIO()
        b.write(Int(self.ID, False))

        # No flags
        
        b.write(Long(self.amount))
        
        b.write(Int(self.nanos))
        
        return b.getvalue()
