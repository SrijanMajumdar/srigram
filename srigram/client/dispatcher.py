import asyncio
from ..types import Message, CallbackQuery

class Dispatcher:
    def __init__(self, client):
        self.client = client
        self.message_handlers = []
        self.callback_query_handlers = []

    async def process_update(self, update):
        if "message" in update:
            message = Message.from_dict(update["message"], client=self.client)
            for handler in self.message_handlers:
                # Basic filtering
                if handler.filters and not handler.filters(message):
                    continue
                asyncio.create_task(handler.callback(self.client, message))
        elif "callback_query" in update:
            callback_query = CallbackQuery.from_dict(update["callback_query"], client=self.client)
            for handler in self.callback_query_handlers:
                # Basic filtering
                if handler.filters and not handler.filters(callback_query):
                    continue
                asyncio.create_task(handler.callback(self.client, callback_query))
