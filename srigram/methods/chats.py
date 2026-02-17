from typing import Union, Dict, Any

class Chats:
    async def sri_ban_chat_member(self, chat_id: Union[int, str], user_id: int):
        return await self._sri_request("banChatMember", {"chat_id": chat_id, "user_id": user_id})

    async def sri_unban_chat_member(self, chat_id: Union[int, str], user_id: int):
        return await self._sri_request("unbanChatMember", {"chat_id": chat_id, "user_id": user_id})

    async def sri_restrict_chat_member(self, chat_id: Union[int, str], user_id: int, permissions: Dict[str, Any]):
        return await self._sri_request("restrictChatMember", {"chat_id": chat_id, "user_id": user_id, "permissions": permissions})

    async def sri_get_chat_member_count(self, chat_id: Union[int, str]):
        return await self._sri_request("getChatMemberCount", {"chat_id": chat_id})

    async def sri_get_chat(self, chat_id: Union[int, str]):
        return await self._sri_request("getChat", {"chat_id": chat_id})
