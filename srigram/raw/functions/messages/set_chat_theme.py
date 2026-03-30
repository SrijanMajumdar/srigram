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


class SetChatTheme(TLObject):  # type: ignore
    """Telegram API function.

    Details:
        - Layer: ``222``
        - ID: ``81202C9``

    Parameters:
        peer (:obj:`InputPeer <srigram.raw.base.InputPeer>`):
            N/A

        theme (:obj:`InputChatTheme <srigram.raw.base.InputChatTheme>`):
            N/A

    Returns:
        :obj:`Updates <srigram.raw.base.Updates>`
    """

    __slots__: List[str] = ["peer", "theme"]

    ID = 0x81202c9
    QUALNAME = "functions.messages.SetChatTheme"

    def __init__(self, *, peer: "raw.base.InputPeer", theme: "raw.base.InputChatTheme") -> None:
        self.peer = peer  # InputPeer
        self.theme = theme  # InputChatTheme

    @staticmethod
    def read(b: BytesIO, *args: Any) -> "SetChatTheme":
        # No flags
        
        peer = TLObject.read(b)
        
        theme = TLObject.read(b)
        
        return SetChatTheme(peer=peer, theme=theme)

    def write(self, *args) -> bytes:
        b = BytesIO()
        b.write(Int(self.ID, False))

        # No flags
        
        b.write(self.peer.write())
        
        b.write(self.theme.write())
        
        return b.getvalue()
