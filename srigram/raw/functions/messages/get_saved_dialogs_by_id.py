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


class GetSavedDialogsByID(TLObject):  # type: ignore
    """Telegram API function.

    Details:
        - Layer: ``222``
        - ID: ``6F6F9C96``

    Parameters:
        ids (List of :obj:`InputPeer <srigram.raw.base.InputPeer>`):
            N/A

        parent_peer (:obj:`InputPeer <srigram.raw.base.InputPeer>`, *optional*):
            N/A

    Returns:
        :obj:`messages.SavedDialogs <srigram.raw.base.messages.SavedDialogs>`
    """

    __slots__: List[str] = ["ids", "parent_peer"]

    ID = 0x6f6f9c96
    QUALNAME = "functions.messages.GetSavedDialogsByID"

    def __init__(self, *, ids: List["raw.base.InputPeer"], parent_peer: "raw.base.InputPeer" = None) -> None:
        self.ids = ids  # Vector<InputPeer>
        self.parent_peer = parent_peer  # flags.1?InputPeer

    @staticmethod
    def read(b: BytesIO, *args: Any) -> "GetSavedDialogsByID":
        
        flags = Int.read(b)
        
        parent_peer = TLObject.read(b) if flags & (1 << 1) else None
        
        ids = TLObject.read(b)
        
        return GetSavedDialogsByID(ids=ids, parent_peer=parent_peer)

    def write(self, *args) -> bytes:
        b = BytesIO()
        b.write(Int(self.ID, False))

        flags = 0
        flags |= (1 << 1) if self.parent_peer is not None else 0
        b.write(Int(flags))
        
        if self.parent_peer is not None:
            b.write(self.parent_peer.write())
        
        b.write(Vector(self.ids))
        
        return b.getvalue()
