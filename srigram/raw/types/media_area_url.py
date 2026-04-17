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


class MediaAreaUrl(TLObject):  # type: ignore
    """Telegram API type.

    Constructor of :obj:`~srigram.raw.base.MediaArea`.

    Details:
        - Layer: ``222``
        - ID: ``37381085``

    Parameters:
        coordinates (:obj:`MediaAreaCoordinates <srigram.raw.base.MediaAreaCoordinates>`):
            N/A

        url (``str``):
            N/A

    """

    __slots__: List[str] = ["coordinates", "url"]

    ID = 0x37381085
    QUALNAME = "types.MediaAreaUrl"

    def __init__(self, *, coordinates: "raw.base.MediaAreaCoordinates", url: str) -> None:
        self.coordinates = coordinates  # MediaAreaCoordinates
        self.url = url  # string

    @staticmethod
    def read(b: BytesIO, *args: Any) -> "MediaAreaUrl":
        # No flags
        
        coordinates = TLObject.read(b)
        
        url = String.read(b)
        
        return MediaAreaUrl(coordinates=coordinates, url=url)

    def write(self, *args) -> bytes:
        b = BytesIO()
        b.write(Int(self.ID, False))

        # No flags
        
        b.write(self.coordinates.write())
        
        b.write(String(self.url))
        
        return b.getvalue()
