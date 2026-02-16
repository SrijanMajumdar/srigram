# Srigram

Srigram is a simple, modern, and asynchronous Telegram Bot API client for Python, designed with a unique "Sri" signature protocol. Built on top of `httpx` and `asyncio`, it provides a robust foundation for building Telegram bots.

## Features

*   **Asynchronous Core**: Fully async using `asyncio` and `httpx`.
*   **"Sri" Protocol**: Strict naming conventions and signature verification.
*   **Type Hinting**: Comprehensive dataclasses for Telegram objects (`Message`, `Chat`, `User`, etc.).
*   **Mixins**: Modular architecture with method mixins.

## Installation

```bash
pip install srigram
```

(Note: As this is a demo package, you may need to install it from source or add the directory to your python path).

## Quickstart

Here is a simple echo bot example adhering to the Sri protocol:

```python
import asyncio
from srigram import SriClient, Message

# Initialize the client with your bot token and mandatory signature
app = SriClient("YOUR_BOT_TOKEN", signature="Sri")

@app.sri_on_message()
async def echo(client: SriClient, message: Message):
    # Reply to the message using the bound method
    # Note: sri_reply_text is a placeholder in this skeleton
    await message.sri_reply_text(f"You said: {message.text}")

if __name__ == "__main__":
    asyncio.run(app.sri_run())
```

## Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

## License

[MIT](https://choosealicense.com/licenses/mit/)
