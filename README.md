<div align="center">
    <h1>Srigram</h1>
    <b>Telegram MTProto API Framework for Python</b>
    <br>
    <br>
    <a href="[https://github.com/SrijanMajumdar](https://github.com/SrijanMajumdar)">Homepage</a> •
    <a href="[https://github.com/SrijanMajumdar/srigram/issues](https://github.com/SrijanMajumdar/srigram/issues)">Issues</a> •
    <a href="[https://t.me/Srigram](https://t.me/Srigram)">Support Chat & News</a>
</div>

<br>

> **Srigram** is an elegant, modern, and asynchronous Telegram MTProto API framework in Python for both users and bots.

---

## ✨ Key Features

* **Bleeding-Edge API Support:** Natively supports the latest Telegram UI updates, including Bot API 9.4+ colored keyboards (`primary`, `danger`, `success`) and Custom Premium Emojis directly on buttons.
* **Fully Asynchronous:** Built from the ground up on `asyncio` to smoothly handle thousands of concurrent requests.
* **Dual Ecosystem:** Write code for both normal Bot Accounts and standard User Accounts (Userbots) using the exact same intuitive API.
* **Modern Syntax:** Clean, easy-to-read syntax inspired by modern Python development standards with minimal boilerplate.
* **Highly Customizable:** Full access to raw MTProto methods for advanced developers who need to dig deep into Telegram's backend.

## ⚙️ Installation

You can install Srigram and its dependencies directly from PyPI using `pip`:

```bash
pip install srigram
```

*Requires Python 3.8 or higher.*

## 🚀 Quick Start

Building your first Srigram bot is incredibly simple. Here is a minimal example to get you started:

```python
from srigram import Sri, filters

app = Sri(
    "my_bot",
    api_id=1234567,
    api_hash="your_api_hash_here",
    bot_token="your_bot_token" # Optional: Only if you are logging in as a bot!
)

@app.on_message(filters.private)
async def hello(client, message):
    await message.reply("Hello from Srigram! 🚀")

if __name__ == "__main__":
    app.run()
```

## 🤝 Community & Support

We welcome contributions and feedback! If you run into bugs, have feature requests, or just want to see what's new:

* **Bug Reports & Feature Requests:** [GitHub Issues](https://github.com/SrijanMajumdar/srigram/issues)
* **Developer Chat & Updates:** [Srigram Telegram Channel](https://t.me/Srigram)

---
<div align="center">
    <i>Built with ❤️ by Srijan Majumdar.</i>
</div>
