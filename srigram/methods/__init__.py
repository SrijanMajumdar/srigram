from .messages.sri_send_message import SriSendMessage
from .messages.sri_edit_message import SriEditMessage
from .base import Methods as BaseMethods

class Methods(SriSendMessage, SriEditMessage, BaseMethods):
    pass
