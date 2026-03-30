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


class UpdateContactNote(TLObject):  # type: ignore
    """Telegram API function.

    Details:
        - Layer: ``222``
        - ID: ``139F63FB``

    Parameters:
        id (:obj:`InputUser <srigram.raw.base.InputUser>`):
            N/A

        note (:obj:`TextWithEntities <srigram.raw.base.TextWithEntities>`):
            N/A

    Returns:
        ``bool``
    """

    __slots__: List[str] = ["id", "note"]

    ID = 0x139f63fb
    QUALNAME = "functions.contacts.UpdateContactNote"

    def __init__(self, *, id: "raw.base.InputUser", note: "raw.base.TextWithEntities") -> None:
        self.id = id  # InputUser
        self.note = note  # TextWithEntities

    @staticmethod
    def read(b: BytesIO, *args: Any) -> "UpdateContactNote":
        # No flags
        
        id = TLObject.read(b)
        
        note = TLObject.read(b)
        
        return UpdateContactNote(id=id, note=note)

    def write(self, *args) -> bytes:
        b = BytesIO()
        b.write(Int(self.ID, False))

        # No flags
        
        b.write(self.id.write())
        
        b.write(self.note.write())
        
        return b.getvalue()
