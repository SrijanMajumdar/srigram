from dataclasses import dataclass, field
from typing import Optional, List, Dict, Any
from ..user_and_chats.user import User
from ..user_and_chats.chat import Chat
from ..inline_mode.inline_keyboard import InlineKeyboardMarkup

@dataclass
class PhotoSize:
    file_id: str
    file_unique_id: str
    width: int
    height: int
    file_size: Optional[int] = None

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'PhotoSize':
        return cls(
            file_id=data['file_id'],
            file_unique_id=data['file_unique_id'],
            width=data['width'],
            height=data['height'],
            file_size=data.get('file_size')
        )

@dataclass
class Animation:
    file_id: str
    file_unique_id: str
    width: int
    height: int
    duration: int
    thumb: Optional[PhotoSize] = None
    file_name: Optional[str] = None
    mime_type: Optional[str] = None
    file_size: Optional[int] = None

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Animation':
        thumb = PhotoSize.from_dict(data['thumb']) if data.get('thumb') else None
        return cls(
            file_id=data['file_id'],
            file_unique_id=data['file_unique_id'],
            width=data['width'],
            height=data['height'],
            duration=data['duration'],
            thumb=thumb,
            file_name=data.get('file_name'),
            mime_type=data.get('mime_type'),
            file_size=data.get('file_size')
        )

@dataclass
class Document:
    file_id: str
    file_unique_id: str
    thumb: Optional[PhotoSize] = None
    file_name: Optional[str] = None
    mime_type: Optional[str] = None
    file_size: Optional[int] = None

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Document':
        thumb = PhotoSize.from_dict(data['thumb']) if data.get('thumb') else None
        return cls(
            file_id=data['file_id'],
            file_unique_id=data['file_unique_id'],
            thumb=thumb,
            file_name=data.get('file_name'),
            mime_type=data.get('mime_type'),
            file_size=data.get('file_size')
        )

class Message:
    def __init__(self, data: Dict[str, Any], client: Any):
        self.sri = client
        self.raw_data = data
        self.message_id = data.get('message_id')
        self.date = data.get('date')
        self.text = data.get('text')
        self.caption = data.get('caption')

        # Chat parsing
        chat_data = data.get('chat', {})
        self.chat_id = chat_data.get('id')
        self.chat = Chat.from_dict(chat_data) if chat_data else None

        # User parsing
        from_user_data = data.get('from')
        self.from_user = User.from_dict(from_user_data) if from_user_data else None

        # Media parsing
        self.photo = [PhotoSize.from_dict(p) for p in data['photo']] if 'photo' in data else None
        self.animation = Animation.from_dict(data['animation']) if 'animation' in data else None
        self.document = Document.from_dict(data['document']) if 'document' in data else None

    async def sri_reply_text(self, text: str):
        await self.sri._sri_request("sendMessage", {"chat_id": self.chat_id, "text": text})

    @classmethod
    def from_dict(cls, data: Dict[str, Any], client: Any = None) -> 'Message':
        # Kept for backward compatibility if needed, but the preferred way is init
        return cls(data, client)
