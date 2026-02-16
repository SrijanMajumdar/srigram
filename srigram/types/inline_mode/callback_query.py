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
