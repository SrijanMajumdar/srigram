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


class SavedMusicIds(TLObject):  # type: ignore
    """Telegram API type.

    Constructor of :obj:`~srigram.raw.base.account.SavedMusicIds`.

    Details:
        - Layer: ``222``
        - ID: ``998D6636``

    Parameters:
        ids (List of ``int`` ``64-bit``):
            N/A

    Functions:
        This object can be returned by 1 function.

        .. currentmodule:: srigram.raw.functions

        .. autosummary::
            :nosignatures:

            account.GetSavedMusicIds
    """

    __slots__: List[str] = ["ids"]

    ID = 0x998d6636
    QUALNAME = "types.account.SavedMusicIds"

    def __init__(self, *, ids: List[int]) -> None:
        self.ids = ids  # Vector<long>

    @staticmethod
    def read(b: BytesIO, *args: Any) -> "SavedMusicIds":
        # No flags
        
        ids = TLObject.read(b, Long)
        
        return SavedMusicIds(ids=ids)

    def write(self, *args) -> bytes:
        b = BytesIO()
        b.write(Int(self.ID, False))

        # No flags
        
        b.write(Vector(self.ids, Long))
        
        return b.getvalue()
