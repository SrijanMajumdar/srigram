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


class CanSendStoryCount(TLObject):  # type: ignore
    """Telegram API type.

    Constructor of :obj:`~srigram.raw.base.stories.CanSendStoryCount`.

    Details:
        - Layer: ``222``
        - ID: ``C387C04E``

    Parameters:
        count_remains (``int`` ``32-bit``):
            N/A

    Functions:
        This object can be returned by 1 function.

        .. currentmodule:: srigram.raw.functions

        .. autosummary::
            :nosignatures:

            stories.CanSendStory
    """

    __slots__: List[str] = ["count_remains"]

    ID = 0xc387c04e
    QUALNAME = "types.stories.CanSendStoryCount"

    def __init__(self, *, count_remains: int) -> None:
        self.count_remains = count_remains  # int

    @staticmethod
    def read(b: BytesIO, *args: Any) -> "CanSendStoryCount":
        # No flags
        
        count_remains = Int.read(b)
        
        return CanSendStoryCount(count_remains=count_remains)

    def write(self, *args) -> bytes:
        b = BytesIO()
        b.write(Int(self.ID, False))

        # No flags
        
        b.write(Int(self.count_remains))
        
        return b.getvalue()
