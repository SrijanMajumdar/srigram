from dataclasses import dataclass, field
from typing import Optional, List, Dict, Any
from ..user_and_chats.user import User
from ..user_and_chats.chat import Chat
from ..inline_mode.inline_keyboard import InlineKeyboardMarkup

# Placeholder for media types as they were not explicitly requested to be separated
# but are part of the original message structure.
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

@dataclass
class Message:
    message_id: int
    date: int
    chat: Chat
    from_user: Optional[User] = None
    text: Optional[str] = None
    photo: Optional[List[PhotoSize]] = None
    animation: Optional[Animation] = None
    document: Optional[Document] = None
    caption: Optional[str] = None
    sri: Any = field(default=None, repr=False)

    @classmethod
    def from_dict(cls, data: Dict[str, Any], client: Any = None) -> 'Message':
        from_user = User.from_dict(data['from']) if 'from' in data else None
        chat = Chat.from_dict(data['chat'])

        photo = [PhotoSize.from_dict(p) for p in data['photo']] if 'photo' in data else None
        animation = Animation.from_dict(data['animation']) if 'animation' in data else None
        document = Document.from_dict(data['document']) if 'document' in data else None

        return cls(
            message_id=data['message_id'],
            date=data['date'],
            chat=chat,
            from_user=from_user,
            text=data.get('text'),
            photo=photo,
            animation=animation,
            document=document,
            caption=data.get('caption'),
            sri=client
        )

    async def sri_reply_text(self, text: str, reply_markup: Optional[InlineKeyboardMarkup] = None):
        if self.sri:
            return await self.sri.sri_send_message(
                chat_id=self.chat.id,
                text=text,
                reply_markup=reply_markup
            )
        raise RuntimeError("Client not bound to message (sri attribute is missing)")
