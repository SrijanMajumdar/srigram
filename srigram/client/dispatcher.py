from ..types import Message

class Dispatcher:
    def __init__(self):
        self.message_handlers = []

    def register_message_handler(self, func):
        self.message_handlers.append(func)

    async def process_update(self, update, client):
        if "message" in update:
            # Initialize Message object as requested
            message = Message(update["message"], client)
            # Iterate through handlers and execute them
            for handler in self.message_handlers:
                await handler(client, message)
