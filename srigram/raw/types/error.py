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


class Error(TLObject):  # type: ignore
    """Telegram API type.

    Constructor of :obj:`~srigram.raw.base.Error`.

    Details:
        - Layer: ``222``
        - ID: ``C4B9F9BB``

    Parameters:
        code (``int`` ``32-bit``):
            N/A

        text (``str``):
            N/A

    """

    __slots__: List[str] = ["code", "text"]

    ID = 0xc4b9f9bb
    QUALNAME = "types.Error"

    def __init__(self, *, code: int, text: str) -> None:
        self.code = code  # int
        self.text = text  # string

    @staticmethod
    def read(b: BytesIO, *args: Any) -> "Error":
        # No flags
        
        code = Int.read(b)
        
        text = String.read(b)
        
        return Error(code=code, text=text)

    def write(self, *args) -> bytes:
        b = BytesIO()
        b.write(Int(self.ID, False))

        # No flags
        
        b.write(Int(self.code))
        
        b.write(String(self.text))
        
        return b.getvalue()
