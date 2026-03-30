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


class FinishPasskeyLogin(TLObject):  # type: ignore
    """Telegram API function.

    Details:
        - Layer: ``222``
        - ID: ``9857AD07``

    Parameters:
        credential (:obj:`InputPasskeyCredential <srigram.raw.base.InputPasskeyCredential>`):
            N/A

        from_dc_id (``int`` ``32-bit``, *optional*):
            N/A

        from_auth_key_id (``int`` ``64-bit``, *optional*):
            N/A

    Returns:
        :obj:`auth.Authorization <srigram.raw.base.auth.Authorization>`
    """

    __slots__: List[str] = ["credential", "from_dc_id", "from_auth_key_id"]

    ID = 0x9857ad07
    QUALNAME = "functions.auth.FinishPasskeyLogin"

    def __init__(self, *, credential: "raw.base.InputPasskeyCredential", from_dc_id: Optional[int] = None, from_auth_key_id: Optional[int] = None) -> None:
        self.credential = credential  # InputPasskeyCredential
        self.from_dc_id = from_dc_id  # flags.0?int
        self.from_auth_key_id = from_auth_key_id  # flags.0?long

    @staticmethod
    def read(b: BytesIO, *args: Any) -> "FinishPasskeyLogin":
        
        flags = Int.read(b)
        
        credential = TLObject.read(b)
        
        from_dc_id = Int.read(b) if flags & (1 << 0) else None
        from_auth_key_id = Long.read(b) if flags & (1 << 0) else None
        return FinishPasskeyLogin(credential=credential, from_dc_id=from_dc_id, from_auth_key_id=from_auth_key_id)

    def write(self, *args) -> bytes:
        b = BytesIO()
        b.write(Int(self.ID, False))

        flags = 0
        flags |= (1 << 0) if self.from_dc_id is not None else 0
        flags |= (1 << 0) if self.from_auth_key_id is not None else 0
        b.write(Int(flags))
        
        b.write(self.credential.write())
        
        if self.from_dc_id is not None:
            b.write(Int(self.from_dc_id))
        
        if self.from_auth_key_id is not None:
            b.write(Long(self.from_auth_key_id))
        
        return b.getvalue()
