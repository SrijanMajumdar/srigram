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


class UpdateSentPhoneCode(TLObject):  # type: ignore
    """Telegram API type.

    Constructor of :obj:`~srigram.raw.base.Update`.

    Details:
        - Layer: ``222``
        - ID: ``504AA18F``

    Parameters:
        sent_code (:obj:`auth.SentCode <srigram.raw.base.auth.SentCode>`):
            N/A

    """

    __slots__: List[str] = ["sent_code"]

    ID = 0x504aa18f
    QUALNAME = "types.UpdateSentPhoneCode"

    def __init__(self, *, sent_code: "raw.base.auth.SentCode") -> None:
        self.sent_code = sent_code  # auth.SentCode

    @staticmethod
    def read(b: BytesIO, *args: Any) -> "UpdateSentPhoneCode":
        # No flags
        
        sent_code = TLObject.read(b)
        
        return UpdateSentPhoneCode(sent_code=sent_code)

    def write(self, *args) -> bytes:
        b = BytesIO()
        b.write(Int(self.ID, False))

        # No flags
        
        b.write(self.sent_code.write())
        
        return b.getvalue()
