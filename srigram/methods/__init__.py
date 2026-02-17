from .messages.sri_send_message import SriSendMessage
from .messages.sri_edit_message import SriEditMessage
from .chats import Chats
from .base import Methods as BaseMethods

class Methods(SriSendMessage, SriEditMessage, Chats, BaseMethods):
    pass
