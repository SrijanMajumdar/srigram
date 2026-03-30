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


class RegisterPasskey(TLObject):  # type: ignore
    """Telegram API function.

    Details:
        - Layer: ``222``
        - ID: ``55B41FD6``

    Parameters:
        credential (:obj:`InputPasskeyCredential <srigram.raw.base.InputPasskeyCredential>`):
            N/A

    Returns:
        :obj:`Passkey <srigram.raw.base.Passkey>`
    """

    __slots__: List[str] = ["credential"]

    ID = 0x55b41fd6
    QUALNAME = "functions.account.RegisterPasskey"

    def __init__(self, *, credential: "raw.base.InputPasskeyCredential") -> None:
        self.credential = credential  # InputPasskeyCredential

    @staticmethod
    def read(b: BytesIO, *args: Any) -> "RegisterPasskey":
        # No flags
        
        credential = TLObject.read(b)
        
        return RegisterPasskey(credential=credential)

    def write(self, *args) -> bytes:
        b = BytesIO()
        b.write(Int(self.ID, False))

        # No flags
        
        b.write(self.credential.write())
        
        return b.getvalue()
