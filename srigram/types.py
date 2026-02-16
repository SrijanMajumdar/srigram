from dataclasses import dataclass, field
from typing import Optional, List, Union, Dict, Any
import json

@dataclass
class User:
    id: int
    is_bot: bool
    first_name: str
    last_name: Optional[str] = None
    username: Optional[str] = None
    language_code: Optional[str] = None

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'User':
        return cls(
            id=data['id'],
            is_bot=data.get('is_bot', False),
            first_name=data['first_name'],
            last_name=data.get('last_name'),
            username=data.get('username'),
            language_code=data.get('language_code')
        )

@dataclass
class Chat:
    id: int
    type: str
    title: Optional[str] = None
    username: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Chat':
        return cls(
            id=data['id'],
            type=data['type'],
            title=data.get('title'),
            username=data.get('username'),
            first_name=data.get('first_name'),
            last_name=data.get('last_name')
        )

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
class InlineKeyboardButton:
    text: str
    url: Optional[str] = None
    callback_data: Optional[str] = None

    def to_dict(self):
        d = {"text": self.text}
        if self.url:
            d["url"] = self.url
        if self.callback_data:
            d["callback_data"] = self.callback_data
        return d

@dataclass
class InlineKeyboardMarkup:
    inline_keyboard: List[List[InlineKeyboardButton]]

    def to_dict(self):
        return {
            "inline_keyboard": [[btn.to_dict() for btn in row] for row in self.inline_keyboard]
        }

    def to_json(self):
        return json.dumps(self.to_dict())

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
    _client: Any = field(default=None, repr=False)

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
            _client=client
        )

    async def reply_text(self, text: str, reply_markup: Optional[InlineKeyboardMarkup] = None):
        if self._client:
            return await self._client.send_message(
                chat_id=self.chat.id,
                text=text,
                reply_markup=reply_markup
            )
        raise RuntimeError("Client not bound to message")

@dataclass
class CallbackQuery:
    id: str
    from_user: User
    chat_instance: str
    message: Optional[Message] = None
    data: Optional[str] = None
    _client: Any = field(default=None, repr=False)

    @classmethod
    def from_dict(cls, data: Dict[str, Any], client: Any = None) -> 'CallbackQuery':
        from_user = User.from_dict(data['from'])
        message = Message.from_dict(data['message'], client) if 'message' in data else None

        return cls(
            id=data['id'],
            from_user=from_user,
            chat_instance=data['chat_instance'],
            message=message,
            data=data.get('data'),
            _client=client
        )

    async def answer(self, text: Optional[str] = None, show_alert: bool = False):
        if self._client:
            return await self._client.answer_callback_query(
                callback_query_id=self.id,
                text=text,
                show_alert=show_alert
            )
        raise RuntimeError("Client not bound to callback query")
