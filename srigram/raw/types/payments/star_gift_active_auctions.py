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


class StarGiftActiveAuctions(TLObject):  # type: ignore
    """Telegram API type.

    Constructor of :obj:`~srigram.raw.base.payments.StarGiftActiveAuctions`.

    Details:
        - Layer: ``222``
        - ID: ``AEF6ABBC``

    Parameters:
        auctions (List of :obj:`StarGiftActiveAuctionState <srigram.raw.base.StarGiftActiveAuctionState>`):
            N/A

        users (List of :obj:`User <srigram.raw.base.User>`):
            N/A

        chats (List of :obj:`Chat <srigram.raw.base.Chat>`):
            N/A

    Functions:
        This object can be returned by 1 function.

        .. currentmodule:: srigram.raw.functions

        .. autosummary::
            :nosignatures:

            payments.GetStarGiftActiveAuctions
    """

    __slots__: List[str] = ["auctions", "users", "chats"]

    ID = 0xaef6abbc
    QUALNAME = "types.payments.StarGiftActiveAuctions"

    def __init__(self, *, auctions: List["raw.base.StarGiftActiveAuctionState"], users: List["raw.base.User"], chats: List["raw.base.Chat"]) -> None:
        self.auctions = auctions  # Vector<StarGiftActiveAuctionState>
        self.users = users  # Vector<User>
        self.chats = chats  # Vector<Chat>

    @staticmethod
    def read(b: BytesIO, *args: Any) -> "StarGiftActiveAuctions":
        # No flags
        
        auctions = TLObject.read(b)
        
        users = TLObject.read(b)
        
        chats = TLObject.read(b)
        
        return StarGiftActiveAuctions(auctions=auctions, users=users, chats=chats)

    def write(self, *args) -> bytes:
        b = BytesIO()
        b.write(Int(self.ID, False))

        # No flags
        
        b.write(Vector(self.auctions))
        
        b.write(Vector(self.users))
        
        b.write(Vector(self.chats))
        
        return b.getvalue()
