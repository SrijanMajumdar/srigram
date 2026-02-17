from dataclasses import dataclass, field
from typing import Optional, Dict, Any, TYPE_CHECKING
from ..user_and_chats.user import User

if TYPE_CHECKING:
    from ..messages_and_media.message import Message

@dataclass
class CallbackQuery:
    id: str
    from_user: User
    chat_instance: str
    message: Optional['Message'] = None
    data: Optional[str] = None
    sri: Any = field(default=None, repr=False)

    async def sri_answer(self, text: str, show_alert: bool = False):
        if self.sri:
            return await self.sri._sri_request(
                "answerCallbackQuery",
                {"callback_query_id": self.id, "text": text, "show_alert": show_alert}
            )
        raise RuntimeError("Client not bound to callback query (sri attribute is missing)")

    @classmethod
    def from_dict(cls, data: Dict[str, Any], client: Any = None) -> 'CallbackQuery':
        # Avoid circular import at runtime
        from ..messages_and_media.message import Message

        from_user = User.from_dict(data['from'])
        message = Message.from_dict(data['message'], client) if 'message' in data else None

        return cls(
            id=data['id'],
            from_user=from_user,
            chat_instance=data['chat_instance'],
            message=message,
            data=data.get('data'),
            sri=client
        )
