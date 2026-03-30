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


class UpdateEmojiGameInfo(TLObject):  # type: ignore
    """Telegram API type.

    Constructor of :obj:`~srigram.raw.base.Update`.

    Details:
        - Layer: ``222``
        - ID: ``FB9C547A``

    Parameters:
        info (:obj:`messages.EmojiGameInfo <srigram.raw.base.messages.EmojiGameInfo>`):
            N/A

    """

    __slots__: List[str] = ["info"]

    ID = 0xfb9c547a
    QUALNAME = "types.UpdateEmojiGameInfo"

    def __init__(self, *, info: "raw.base.messages.EmojiGameInfo") -> None:
        self.info = info  # messages.EmojiGameInfo

    @staticmethod
    def read(b: BytesIO, *args: Any) -> "UpdateEmojiGameInfo":
        # No flags
        
        info = TLObject.read(b)
        
        return UpdateEmojiGameInfo(info=info)

    def write(self, *args) -> bytes:
        b = BytesIO()
        b.write(Int(self.ID, False))

        # No flags
        
        b.write(self.info.write())
        
        return b.getvalue()
