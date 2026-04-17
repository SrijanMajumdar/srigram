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


class InputInvoiceStarGiftDropOriginalDetails(TLObject):  # type: ignore
    """Telegram API type.

    Constructor of :obj:`~srigram.raw.base.InputInvoice`.

    Details:
        - Layer: ``222``
        - ID: ``923D8D1``

    Parameters:
        stargift (:obj:`InputSavedStarGift <srigram.raw.base.InputSavedStarGift>`):
            N/A

    """

    __slots__: List[str] = ["stargift"]

    ID = 0x923d8d1
    QUALNAME = "types.InputInvoiceStarGiftDropOriginalDetails"

    def __init__(self, *, stargift: "raw.base.InputSavedStarGift") -> None:
        self.stargift = stargift  # InputSavedStarGift

    @staticmethod
    def read(b: BytesIO, *args: Any) -> "InputInvoiceStarGiftDropOriginalDetails":
        # No flags
        
        stargift = TLObject.read(b)
        
        return InputInvoiceStarGiftDropOriginalDetails(stargift=stargift)

    def write(self, *args) -> bytes:
        b = BytesIO()
        b.write(Int(self.ID, False))

        # No flags
        
        b.write(self.stargift.write())
        
        return b.getvalue()
