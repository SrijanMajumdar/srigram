<div align="center">
    <h1>Srigram</h1>
    <b>High-Performance Telegram MTProto API Framework for Python</b>
    <br>
    <br>

[![PyPI version](https://img.shields.io/pypi/v/srigram?color=blue&logo=pypi&logoColor=white)](https://pypi.org/project/srigram/)
[![Python versions](https://img.shields.io/pypi/pyversions/srigram?logo=python&logoColor=white)](https://pypi.org/project/srigram/)
[![License](https://img.shields.io/github/license/SrijanMajumdar/srigram)](https://github.com/SrijanMajumdar/srigram/blob/main/LICENSE)
[![Telegram Support](https://img.shields.io/badge/Telegram-Support%20Chat-blue?logo=telegram)](https://t.me/Srigram)

</div>

<br>

> **Srigram** is an elegant, asynchronous, and deeply customizable Python framework built directly on top of the Telegram MTProto API. It empowers developers to build highly scalable bots and user accounts with minimal boilerplate.

---

## ⚡️ Why Srigram?

When building production-grade Telegram applications, you need a framework that doesn't just work, but stays ahead of the curve. 

* **Modern UI Support:** Natively supports the latest Telegram UI updates, including Bot API 9.4+ colored keyboards (`primary`, `danger`, `success`) and Custom Premium Emojis directly on buttons.
* **High-Concurrency Ready:** Engineered from the ground up on Python's `asyncio` to handle thousands of concurrent updates seamlessly.
* **Unified Ecosystem:** Write identical, intuitive code for both standard Bot Accounts and User Accounts (Userbots). 
* **Direct MTProto Access:** Built for power users. Drop down to raw MTProto schema methods whenever you need precise control over Telegram's backend.

## ⚙️ Installation

Install Srigram and its core dependencies via PyPI:

```bash
pip install -U srigram
```
*Requires Python 3.8 or higher.*

## 🚀 Quick Start

### 1. The Standard Bot
Building a highly responsive bot takes less than 15 lines of code.

```python
from srigram import Client, filters

app = Client(
    "my_bot",
    api_id=1234567,
    api_hash="your_api_hash_here",
    bot_token="your_bot_token"
)

@app.on_message(filters.command("start") & filters.private)
async def hello(client, message):
    await message.reply_text("Hello from Srigram! 🚀")

if __name__ == "__main__":
    app.run()
```

### 2. Advanced: Smart Keyboards & Custom Emojis
Srigram makes it incredibly easy to utilize advanced Telegram UI features natively.

```python
from srigram import Client, filters
from srigram.types import InlineKeyboardMarkup, InlineKeyboardButton

@app.on_message(filters.command("menu"))
async def send_menu(client, message):
    keyboard = InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton(
                    "Confirm Action", 
                    callback_data="confirm", 
                    style="success", # Renders a green button
                    icon_custom_emoji_id=5368324170671202286 # Native premium emoji support
                )
            ]
        ]
    )
    
    await message.reply_text("Please confirm your action below:", reply_markup=keyboard)
```

## 🤝 Contributing & Support

Srigram is actively maintained and thrives on community feedback. Whether you are hunting bugs, proposing features, or just want to show off what you've built:

* **Issue Tracker:** [Report bugs or request features](https://github.com/SrijanMajumdar/srigram/issues)
* **Community & News:** [Join the Srigram Telegram Channel](https://t.me/Srigram)

---
<div align="center">
    <i>Engineered with ❤️ by Srijan Majumdar.</i>
</div>
