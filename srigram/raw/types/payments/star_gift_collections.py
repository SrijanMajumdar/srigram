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


class StarGiftCollections(TLObject):  # type: ignore
    """Telegram API type.

    Constructor of :obj:`~srigram.raw.base.payments.StarGiftCollections`.

    Details:
        - Layer: ``222``
        - ID: ``8A2932F3``

    Parameters:
        collections (List of :obj:`StarGiftCollection <srigram.raw.base.StarGiftCollection>`):
            N/A

    Functions:
        This object can be returned by 1 function.

        .. currentmodule:: srigram.raw.functions

        .. autosummary::
            :nosignatures:

            payments.GetStarGiftCollections
    """

    __slots__: List[str] = ["collections"]

    ID = 0x8a2932f3
    QUALNAME = "types.payments.StarGiftCollections"

    def __init__(self, *, collections: List["raw.base.StarGiftCollection"]) -> None:
        self.collections = collections  # Vector<StarGiftCollection>

    @staticmethod
    def read(b: BytesIO, *args: Any) -> "StarGiftCollections":
        # No flags
        
        collections = TLObject.read(b)
        
        return StarGiftCollections(collections=collections)

    def write(self, *args) -> bytes:
        b = BytesIO()
        b.write(Int(self.ID, False))

        # No flags
        
        b.write(Vector(self.collections))
        
        return b.getvalue()
