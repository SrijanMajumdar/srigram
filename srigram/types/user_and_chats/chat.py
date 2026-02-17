from dataclasses import dataclass
from typing import Optional, Dict, Any

from dataclasses import dataclass, field

@dataclass
class Chat:
    id: int
    type: str
    title: Optional[str] = None
    username: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    sri: Any = field(default=None, repr=False)

    async def sri_ban_member(self, user_id: int):
        if self.sri:
            return await self.sri.sri_ban_chat_member(self.id, user_id)
        raise RuntimeError("Client not bound to chat (sri attribute is missing)")

    async def sri_unban_member(self, user_id: int):
        if self.sri:
            return await self.sri.sri_unban_chat_member(self.id, user_id)
        raise RuntimeError("Client not bound to chat (sri attribute is missing)")

    async def sri_get_member_count(self):
        if self.sri:
            return await self.sri.sri_get_chat_member_count(self.id)
        raise RuntimeError("Client not bound to chat (sri attribute is missing)")

    @classmethod
    def from_dict(cls, data: Dict[str, Any], client: Any = None) -> 'Chat':
        return cls(
            id=data['id'],
            type=data['type'],
            title=data.get('title'),
            username=data.get('username'),
            first_name=data.get('first_name'),
            last_name=data.get('last_name'),
            sri=client
        )
