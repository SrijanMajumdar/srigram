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


class BusinessAwayMessageScheduleOutsideWorkHours(TLObject):  # type: ignore
    """Telegram API type.

    Constructor of :obj:`~srigram.raw.base.BusinessAwayMessageSchedule`.

    Details:
        - Layer: ``222``
        - ID: ``C3F2F501``

    Parameters:
        No parameters required.

    """

    __slots__: List[str] = []

    ID = 0xc3f2f501
    QUALNAME = "types.BusinessAwayMessageScheduleOutsideWorkHours"

    def __init__(self) -> None:
        pass

    @staticmethod
    def read(b: BytesIO, *args: Any) -> "BusinessAwayMessageScheduleOutsideWorkHours":
        # No flags
        
        return BusinessAwayMessageScheduleOutsideWorkHours()

    def write(self, *args) -> bytes:
        b = BytesIO()
        b.write(Int(self.ID, False))

        # No flags
        
        return b.getvalue()
