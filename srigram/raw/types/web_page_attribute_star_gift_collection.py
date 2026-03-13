#  # Srigram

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


class WebPageAttributeStarGiftCollection(TLObject):  # type: ignore
    """Telegram API type.

    Constructor of :obj:`~srigram.raw.base.WebPageAttribute`.

    Details:
        - Layer: ``222``
        - ID: ``31CAD303``

    Parameters:
        icons (List of :obj:`Document <srigram.raw.base.Document>`):
            N/A

    """

    __slots__: List[str] = ["icons"]

    ID = 0x31cad303
    QUALNAME = "types.WebPageAttributeStarGiftCollection"

    def __init__(self, *, icons: List["raw.base.Document"]) -> None:
        self.icons = icons  # Vector<Document>

    @staticmethod
    def read(b: BytesIO, *args: Any) -> "WebPageAttributeStarGiftCollection":
        # No flags
        
        icons = TLObject.read(b)
        
        return WebPageAttributeStarGiftCollection(icons=icons)

    def write(self, *args) -> bytes:
        b = BytesIO()
        b.write(Int(self.ID, False))

        # No flags
        
        b.write(Vector(self.icons))
        
        return b.getvalue()
