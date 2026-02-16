# Srigram

Srigram is a simple, modern, and asynchronous Telegram Bot API client for Python, designed to mimic the clean and elegant syntax of Pyrogram. Built on top of `httpx` and `asyncio`, it provides a robust foundation for building Telegram bots.

## Features

*   **Asynchronous Core**: Fully async using `asyncio` and `httpx`.
*   **Decorator-based Dispatcher**: Register handlers easily with `@client.on_message`.
*   **Type Hinting**: Comprehensive dataclasses for Telegram objects (`Message`, `Chat`, `User`, etc.).
*   **Bound Methods**: Convenience methods like `message.reply_text()` and `callback_query.answer()`.
*   **Media Support**: Send photos, documents, videos, and animations via URL, file ID, or local file upload.

## Installation

```bash
pip install srigram
```

(Note: As this is a demo package, you may need to install it from source or add the directory to your python path).

## Quickstart

Here is a simple echo bot example:

```python
import asyncio
from srigram import Client, Message

# Initialize the client with your bot token
app = Client("YOUR_BOT_TOKEN")

@app.on_message
async def echo(client: Client, message: Message):
    # Reply to the message using the bound method
    await message.reply_text(f"You said: {message.text}")

if __name__ == "__main__":
    asyncio.run(app.run())
```

## Inline Keyboards

Srigram supports Inline Keyboards and Callback Queries.

```python
from srigram import Client, Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
import asyncio

app = Client("YOUR_BOT_TOKEN")

@app.on_message
async def start(client: Client, message: Message):
    if message.text == "/start":
        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("Click Me", callback_data="clicked")]
        ])
        await message.reply_text("Here is a button:", reply_markup=keyboard)

@app.on_callback_query
async def handle_callback(client: Client, query: CallbackQuery):
    if query.data == "clicked":
        await query.answer("You clicked the button!", show_alert=True)
        # You can also edit the message
        await client.edit_message_text(
            chat_id=query.message.chat.id,
            message_id=query.message.message_id,
            text="Button clicked!"
        )

if __name__ == "__main__":
    asyncio.run(app.run())
```

## Sending Media

You can send media using URLs, file IDs, or local files.

```python
@app.on_message
async def send_photo_example(client: Client, message: Message):
    # Send from URL
    await client.send_photo(message.chat.id, "https://example.com/image.jpg", caption="From URL")

    # Send from local file
    await client.send_photo(message.chat.id, "path/to/image.png", caption="From File")
```

## Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

## License

[MIT](https://choosealicense.com/licenses/mit/)
